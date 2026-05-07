# Generated migration for adding image fields to Caption model

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('captions', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='caption',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='captions/%Y/%m/%d/'),
        ),
        migrations.AddField(
            model_name='caption',
            name='image_description',
            field=models.TextField(blank=True, null=True),
        ),
    ]
