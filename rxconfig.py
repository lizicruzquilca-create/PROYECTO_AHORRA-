import os
import reflex as rx
from reflex_base.plugins.sitemap import SitemapPlugin

class AhorraConfig(rx.Config):
    pass

config = AhorraConfig(
    app_name="ahorra_plus",
    db_url=os.environ.get("DB_URL", "sqlite:///db/ahorra_plus.db"),
    frontend_port=3000,
    backend_port=int(os.environ.get("PORT", 8000)),
    disable_plugins=[SitemapPlugin],
)
