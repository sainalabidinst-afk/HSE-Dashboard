# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.building.build_main import Analysis, PYZ, EXE
import os

frontend_dir = os.path.join(os.getcwd(), "dashboard")

a = Analysis(
    ["backend/app/main_light.py"],
    pathex=["."],
    binaries=[],
    datas=[
        (frontend_dir, "dashboard"),
    ] + ([(".env", ".")] if os.path.exists(".env") else []),
    hiddenimports=[
        "fastapi",
        "uvicorn",
        "sqlalchemy",
        "pydantic",
        "pydantic_settings",
        "app.config_light",
        "app.database_light",
        "app.models.lightweight",
        "app.repositories.lightweight",
        "app.services.lightweight",
        "app.controllers.lightweight",
        "app.schemas.lightweight",
        "app.schemas",
        "app.utils.lightweight_auth",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["matplotlib", "scipy", "pandas", "numpy", "PIL", "lxml", "openpyxl", "pytest", "black", "flake8", "mypy", "ruff", "opentelemetry", "celery", "redis", "psycopg2"],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)

a.datas = [d for d in a.datas if d[0]]

pyz = PYZ(a.pure, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="HSE_Dashboard",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
