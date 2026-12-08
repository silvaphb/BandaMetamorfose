from django.db import migrations, models


class AddFieldIfMissing(migrations.AddField):
    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        model = to_state.apps.get_model(app_label, self.model_name)
        field_column = model._meta.get_field(self.name).column

        with schema_editor.connection.cursor() as cursor:
            columns = {
                column.name
                for column in schema_editor.connection.introspection.get_table_description(
                    cursor,
                    model._meta.db_table,
                )
            }

        if field_column not in columns:
            super().database_forwards(app_label, schema_editor, from_state, to_state)


def ensure_user_profile_columns(apps, schema_editor):
    User = apps.get_model('user', 'User')
    table_name = User._meta.db_table

    with schema_editor.connection.cursor() as cursor:
        columns = {
            column.name
            for column in schema_editor.connection.introspection.get_table_description(
                cursor,
                table_name,
            )
        }

    for field_name in (
        'name',
        'instrument',
        'funcao',
        'city',
        'first_on',
        'years_old',
        'avatar_url',
        'biotext',
        'description',
        'ins',
        'social_link',
    ):
        field = User._meta.get_field(field_name)
        if field.column not in columns:
            schema_editor.add_field(User, field)
            columns.add(field.column)


class Migration(migrations.Migration):

    dependencies = [
        ('user', '0004_user_band_profile_fields'),
    ]

    operations = [
        AddFieldIfMissing(
            model_name='user',
            name='years_old',
            field=models.IntegerField(default=0),
        ),
        migrations.RunPython(ensure_user_profile_columns, migrations.RunPython.noop),
    ]
