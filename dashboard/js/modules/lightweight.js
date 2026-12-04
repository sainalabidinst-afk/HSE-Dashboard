/**
 * HSE Lightweight Module
 * 5 core pages: Executive, Daily Ops, Incident, Training, Environmental
 * Calls /lightweight/* FastAPI endpoints
 */

const LightweightModule = (() => {
    let charts = {};

    async function fetchKPI(siteId = 'all') {
        try {
            const params = new URLSearchParams({ site_id: siteId });
            const data = await API.get(`/lightweight/dashboard/kpi?${params}`);
            return data;
        } catch (e) {
            console.error('Failed to fetch KPI:', e);
            return [];
        }
    }

    async function fetchIncidentStats(siteId = 'all') {
        try {
            const params = new URLSearchParams({ site_id: siteId });
            return await API.get(`/lightweight/incidents/stats?${params}`);
        } catch (e) {
            console.error('Failed to fetch incident stats:', e);
            return { total: 0, by_severity: {}, by_category: {}, fatality_count: 0 };
        }
    }

    async function fetchIncidents(siteId = 'all', page = 1, pageSize = 50) {
        try {
            const params = new URLSearchParams({ site_id: siteId, page, page_size: pageSize });
            return await API.get(`/lightweight/incidents?${params}`);
        } catch (e) {
            console.error('Failed to fetch incidents:', e);
            return { items: [], total: 0 };
        }
    }

    async function fetchTrainings(siteId = 'all', page = 1, pageSize = 50) {
        try {
            const params = new URLSearchParams({ site_id: siteId, page, page_size: pageSize });
            return await API.get(`/lightweight/training?${params}`);
        } catch (e) {
            console.error('Failed to fetch training:', e);
            return { items: [], total: 0 };
        }
    }

    async function fetchEnvironmental(siteId = 'all', page = 1, pageSize = 50) {
        try {
            const params = new URLSearchParams({ site_id: siteId, page, page_size: pageSize });
            return await API.get(`/lightweight/environmental?${params}`);
        } catch (e) {
            console.error('Failed to fetch environmental:', e);
            return { items: [], total: 0 };
        }
    }

    async function fetchPTW(siteId = 'all', page = 1, pageSize = 50) {
        try {
            const params = new URLSearchParams({ site_id: siteId, page, page_size: pageSize });
            return await API.get(`/lightweight/ptw?${params}`);
        } catch (e) {
            console.error('Failed to fetch PTW:', e);
            return { items: [], total: 0 };
        }
    }

    async function fetchSites() {
        try {
            return await API.get('/lightweight/sites');
        } catch (e) {
            console.error('Failed to fetch sites:', e);
            return [];
        }
    }

    function renderKPICards(containerId, kpis) {
        const container = document.getElementById(containerId);
        if (!container) return;
        container.innerHTML = kpis.map(k => `
            <div class="card kpi ${k.status || 'gray'}">
                <div class="label">${k.label}</div>
                <div class="val">${k.value}${k.unit ? ' ' + k.unit : ''}</div>
                <div class="sub">${k.subtext || ''}</div>
            </div>
        `).join('');
    }

    function renderTable(containerId, items, columns) {
        const container = document.getElementById(containerId);
        if (!container) return;
        const header = columns.map(c => `<th>${c}</th>`).join('');
        const rows = items.map(item => {
            const cells = columns.map(c => {
                const val = item[c.toLowerCase().replace(' ', '_')] || item[c] || '';
                return `<td>${val}</td>`;
            }).join('');
            return `<tr>${cells}</tr>`;
        }).join('');
        container.innerHTML = `<table><thead><tr>${header}</tr></thead><tbody>${rows}</tbody></table>`;
    }

    async function initExecutiveView(siteId) {
        const kpis = await fetchKPI(siteId);
        renderKPICards('lightweight-kpi', kpis);

        const stats = await fetchIncidentStats(siteId);
        document.getElementById('lightweight-incident-count').textContent = stats.total;
        document.getElementById('lightweight-fatality-count').textContent = stats.fatality_count;
    }

    async function initIncidentView(siteId) {
        const data = await fetchIncidents(siteId);
        const columns = ['Incident ID', 'Type', 'Category', 'Severity', 'Status', 'Location', 'Date'];
        renderTable('lightweight-incident-table', data.items, columns);
    }

    async function initTrainingView(siteId) {
        const data = await fetchTrainings(siteId);
        const columns = ['Training ID', 'Program', 'Date', 'Expiry', 'Status'];
        renderTable('lightweight-training-table', data.items, columns);
    }

    async function initEnvironmentalView(siteId) {
        const data = await fetchEnvironmental(siteId);
        const columns = ['Env ID', 'Parameter', 'Value', 'Threshold', 'Exceeded', 'Date'];
        renderTable('lightweight-env-table', data.items, columns);
    }

    async function initDailyOpsView(siteId) {
        const [ptw, incidents, env] = await Promise.all([
            fetchPTW(siteId),
            fetchIncidents(siteId),
            fetchEnvironmental(siteId),
        ]);

        document.getElementById('lightweight-ptw-open').textContent = ptw.items.filter(p => p.ptw_status === 'OPEN').length;
        document.getElementById('lightweight-incident-today').textContent = incidents.items.length;
        document.getElementById('lightweight-env-exceed').textContent = env.items.filter(e => e.exceeded).length;
    }

    return {
        initExecutiveView,
        initIncidentView,
        initTrainingView,
        initEnvironmentalView,
        initDailyOpsView,
        fetchSites,
    };
})();

// Register with HSEApp
HSEApp.registerModule('lightweight-executive', {
    init: (view) => { if (view === 'dashboard') LightweightModule.initExecutiveView('all'); }
});
HSEApp.registerModule('lightweight-daily-ops', {
    init: (view) => { if (view === 'dashboard') LightweightModule.initDailyOpsView('all'); }
});
HSEApp.registerModule('lightweight-incidents', {
    init: (view) => { if (view === 'dashboard') LightweightModule.initIncidentView('all'); }
});
HSEApp.registerModule('lightweight-training', {
    init: (view) => { if (view === 'dashboard') LightweightModule.initTrainingView('all'); }
});
HSEApp.registerModule('lightweight-environmental', {
    init: (view) => { if (view === 'dashboard') LightweightModule.initEnvironmentalView('all'); }
});
