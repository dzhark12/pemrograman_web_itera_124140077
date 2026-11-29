from alembic import context
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from pathlib import Path

from products_api.models import get_database_url
from products_api.models.meta import Base

config = context.config
setup_logging(config.config_file_name)
target_metadata = Base.metadata


def run_migrations_offline():
    url = get_database_url()
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    settings = get_appsettings(config.config_file_name)
    # Tests use their isolated SQLite database from testing.ini. For other
    # configs, use the application's PostgreSQL URL from the environment.
    if Path(config.config_file_name).name != 'testing.ini':
        settings['sqlalchemy.url'] = get_database_url()
    connectable = engine_from_config(settings, prefix='sqlalchemy.')

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
