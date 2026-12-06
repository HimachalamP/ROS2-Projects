from setuptools import find_packages, setup

package_name = 'interface_params_launch'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='HimachalamP',
    maintainer_email='himachalam.padmaraju@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "acc_publisher = interface_params_launch.acc_publisher:main",
            "acc_subscriber = interface_params_launch.acc_subscriber:main",
            "trigger_points_server = interface_params_launch.trigger_points_server:main",
            "trigger_points_client = interface_params_launch.trigger_points_client:main",
            "publisher_with_params = interface_params_launch.publisher_with_params:main",
        ],
    },
)
