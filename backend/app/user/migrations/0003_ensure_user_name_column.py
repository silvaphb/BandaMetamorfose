from django.db import migrations


def ensure_name_column(apps, schema_editor):
    User = apps.get_model('user', 'User')
    table_name = User._meta.db_table
    name_field = User._meta.get_field('name')

    with schema_editor.connection.cursor() as cursor:
        columns = {
            column.name
            for column in schema_editor.connection.introspection.get_table_description(
                cursor,
                table_name,
            )
        }

    if name_field.column not in columns:
        schema_editor.add_field(User, name_field)


class Migration(migrations.Migration):

    dependencies = [
        ('user', '0002_user_profile_fields'),
    ]

    operations = [
        migrations.RunPython(ensure_name_column),
    ]
