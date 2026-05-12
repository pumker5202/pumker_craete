import os
from glob import glob

from setuptools import setup

package_name = "pc_cartographer_bringup"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.lua")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="pumker5202",
    maintainer_email="pumker5202@users.noreply.github.com",
    description="PC Cartographer bringup for Pi sensor split",
    license="Apache-2.0",
)
