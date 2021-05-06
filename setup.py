from setuptools import setup

setup(
        name='yolov5',
        packages=['models', 'utils'],
        include_package_data=True,
        version='1.0.1',
        install_requires=['Cython', 'matplotlib>=3.2.2', 'opencv-python>=4.1.2', 'numpy>=1.18.5', 'pillow',
                          'PyYAML>=5.3.1', 'scipy>=1.4.1', 'tensorboard>=2.4.1', 'torch>=1.7.0', 'torchvision>=0.8.1',
                          'tqdm>=4.41.0', 'seaborn>=0.11.0', 'pandas', 'thop']
       )
