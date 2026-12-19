project('stock-monitor',
  version: '5.12.0',
  meson_version: '>= 0.59.0',
)

py_sources = [
  'stock_monitor.py',
  'tax_module.py',
  'translations.py',
  'tax_translations.py',
  'help_texts.py',
  'world_map.py',
  'config.py',
  'market_data.py',
  'portfolio_db.py',
  'portfolio_analysis.py',
  'portfolio_analysis_extended.py',
  'portfolio_analysis_texts.py',
  'etf_holdings.py',
  'stress_test.py',
  'stress_test_translations.py',
  'komplex.py',
  'komplex_translations.py',
  'screener.py',
  'stock_rating.py',
  'mc_scenarios.py',
  'dividend_account.py',
  'dividend_account_translations.py',
  'realized_gains.py',
  'realized_gains_translations.py',
  'yf_quick.py',
  'theme.py',
  'analyst_data.py',
]

install_data(py_sources,
  install_dir: get_option('prefix') / 'lib' / 'stock-monitor',
)

install_data('dividend_lists.json',
  install_dir: get_option('prefix') / 'lib' / 'stock-monitor',
)

install_data('Demo.smpf',
  install_dir: get_option('prefix') / 'lib' / 'stock-monitor',
)

install_data('stock-monitor-256.png',
  install_dir: get_option('prefix') / 'share' / 'icons' / 'hicolor' / '256x256' / 'apps',
  rename: 'io.github.StockMonitorCH.stock-monitor.png',
)

install_data('io.github.StockMonitorCH.stock-monitor.desktop',
  install_dir: get_option('prefix') / 'share' / 'applications',
)

install_data('io.github.StockMonitorCH.stock-monitor.metainfo.xml',
  install_dir: get_option('prefix') / 'share' / 'metainfo',
)

install_data('stock-monitor-flatpak.sh',
  install_dir: get_option('prefix') / 'bin',
  rename: 'stock-monitor',
  install_mode: 'rwxr-xr-x',
)
