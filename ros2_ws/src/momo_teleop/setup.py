from setuptools import find_packages, setup

package_name = 'momo_teleop'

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
    maintainer='adam',
    maintainer_email='197518841+Biszu102@users.noreply.github.com',
    description='Sterowanie robotem z klawiatury (WASD) - publikuje geometry_msgs/Twist na /cmd_vel',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'teleop_node = momo_teleop.teleop_node:main'
        ],
    },
)
