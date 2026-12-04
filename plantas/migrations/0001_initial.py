from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Planta',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=50)),
                ('categoria', models.CharField(choices=[('flor', '🌸 Flor'), ('hortalica', '🥬 Hortaliça'), ('erva', '🌿 Erva aromática'), ('suculenta', '🌵 Suculenta'), ('fruta', '🍓 Frutífera')], max_length=20)),
                ('rega_dias', models.PositiveIntegerField(default=3)),
                ('descricao', models.TextField(blank=True)),
                ('regas', models.PositiveIntegerField(default=0)),
            ],
            options={
                'ordering': ['nome'],
            },
        ),
    ]
