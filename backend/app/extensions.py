from flask_sqlalchemy import SQLAlchemy

# Create the SQLAlchemy database object here (unattached to an app yet)
# so models can import `db` without causing circular imports.
db = SQLAlchemy()
