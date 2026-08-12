from setuptools import find_packages, setup

package_name = 'my_launch_practice'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
   entry_points={
    'console_scripts': [
        'root_node = my_launch_practice.root_node:main',
        'node_a = my_launch_practice.node_a:main',
        'node_b = my_launch_practice.node_b:main',
        'aggregator_node = my_launch_practice.aggregator_node:main',
        ],
    }, 
)
