# Fixtures Directory

This directory contains initial data and test data for the system.

## Files

- `users.json` - Initial users and roles
- `roles.json` - System roles and permissions
- `test_data.json` - Test data for development

## Loading Fixtures

```bash
# Load all fixtures
python manage.py loaddata fixtures/roles.json
python manage.py loaddata fixtures/users.json
python manage.py loaddata fixtures/test_data.json
```

## Creating Fixtures

```bash
# Export data to fixture
python manage.py dumpdata authentication.Role --indent 2 > fixtures/roles.json
python manage.py dumpdata authentication.User --indent 2 > fixtures/users.json
```

