import ast
import math
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
import yaml
from tf2_robot_project.model import square
root=Path(__file__).resolve().parents[1]
robot=ET.parse(root/'urdf/mobile_robot.urdf')

class Lab(unittest.TestCase):
    def test_cycle(self):
        for t,expected in [(0,(0,0)),(5,(1,0)),(10,(1,1)),(15,(0,1)),(20,(0,0))]:
            self.assertEqual(square(t,.2,1.)[:2],expected)
        self.assertAlmostEqual(square(7,.2,1.)[2], math.pi/2)

    def test_config(self):
        self.assertEqual(yaml.safe_load((root/'config/robot.yaml').read_text())['simulator']['ros__parameters']['optical_xyz'],[0,0,2])
        self.assertEqual(yaml.safe_load((root/'rviz/tf2_robot.rviz').read_text())['Visualization Manager']['Global Options']['Fixed Frame'],'odom')

    def test_tree(self):
        links={l.get('name') for l in robot.findall('link')}
        parents={j.find('child').get('link'):j.find('parent').get('link') for j in robot.findall('joint')}
        self.assertEqual(len(parents),len(robot.findall('joint')))
        self.assertEqual(links-set(parents),{'base_link'})
        for link in links:
            for _ in links:
                if link=='base_link': break
                link=parents[link]
            self.assertEqual(link,'base_link')

    def test_mount(self):
        x,y,z=0,0,2
        for child in ['camera_optical_frame','camera_link']:
            j=next(j for j in robot.findall('joint') if j.find('child').get('link')==child)
            r,p,w=map(float,j.find('origin').get('rpy').split())
            dx,dy,dz=map(float,j.find('origin').get('xyz').split())
            self.assertEqual(p,0)
            y,z=y*math.cos(r)-z*math.sin(r),y*math.sin(r)+z*math.cos(r)
            x,y,z=dx+x*math.cos(w)-y*math.sin(w),dy+x*math.sin(w)+y*math.cos(w),dz+z
        self.assertLess(math.dist((x,y,z),(1.71421356,1.41421356,.15)),1e-7)

    def test_syntax(self):
        ET.parse(root/'package.xml')
        for d in ('launch','tf2_robot_project'):
            for f in (root/d).glob('*.py'):
                ast.parse(f.read_text())

    def test_replay(self):
        tree=ast.parse((root/'launch/tf2_robot.launch.py').read_text())
        nodes=[{k.arg:ast.unparse(k.value) for k in n.keywords} for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='Node']
        live={n['executable'] for n in nodes if 'UnlessCondition' in n.get('condition','')}
        self.assertEqual(live,{"'simulator'","'joint_state_publisher'"})
        self.assertTrue(any(n['executable']=="'perception'" and 'condition' not in n for n in nodes))
