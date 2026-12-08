from django.db import migrations, models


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


class AddFieldIfMissing(migrations.AddField):
    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        model = to_state.apps.get_model(app_label, self.model_name)
        table_name = model._meta.db_table
        field_column = model._meta.get_field(self.name).column

        with schema_editor.connection.cursor() as cursor:
            columns = {
                column.name
                for column in schema_editor.connection.introspection.get_table_description(
                    cursor,
                    table_name,
                )
            }

        if field_column not in columns:
            super().database_forwards(app_label, schema_editor, from_state, to_state)


class Migration(migrations.Migration):

    dependencies = [
        ('user', '0003_ensure_user_name_column'),
    ]

    operations = [
        migrations.RunPython(ensure_name_column, migrations.RunPython.noop),
        AddFieldIfMissing(
            model_name='user',
            name='instrument',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        AddFieldIfMissing(
            model_name='user',
            name='funcao',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        AddFieldIfMissing(
            model_name='user',
            name='city',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        AddFieldIfMissing(
            model_name='user',
            name='first_on',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
    ]
