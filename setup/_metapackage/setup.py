import setuptools

with open('VERSION.txt', 'r') as f:
    version = f.read().strip()

setuptools.setup(
    name="odoo14-addons-open-synergy-ssi-school-duty-roster",
    description="Meta package for open-synergy-ssi-school-duty-roster Odoo addons",
    version=version,
    install_requires=[
        'odoo14-addon-ssi_school_duty_log',
        'odoo14-addon-ssi_school_duty_roster',
    ],
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Odoo',
        'Framework :: Odoo :: 14.0',
    ]
)
