from setuptools import setup
from glob import glob

p = 'tf2_robot_project'
setup(name=p, version='0.8.0', packages=[p],
      data_files=[('share/ament_index/resource_index/packages', ['resource/'+p]),
                  ('share/'+p, ['package.xml'])] +
                 [('share/'+p+'/'+d, glob(d+'/*.*')) for d in ('launch','config','rviz','urdf')],
      install_requires=['setuptools'], tests_require=['pytest'],
      entry_points={'console_scripts': [
          f'{s} = {p}.{s}:main' for s in ('simulator','perception','verify')]})
