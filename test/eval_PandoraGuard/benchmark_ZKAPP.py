#!/usr/bin/env python3
# usage ./benchmark.py [example_dir]
# (example_dir contains subdirectories with example sol/zkay and scenario files)

# requires installed memory-profiler and zkay packages

import os
import datetime
import sys
import shutil
from enum import Enum

from dynamiczk.transform_zkay_for_consistency.params_transform import local_var_supplement
from dynamiczk.transform_zkay_for_consistency.upgrade_transform import enable_upgradeable
from dynamiczk.transform_zkay_for_consistency.code_transform import transform_zkay, TransformationType


class BaselineType(Enum):
    MIGRATE = 1
    PROXY = 2
    TOOL = 3

file_dir = os.path.realpath(os.path.dirname(__file__))
base_dir = os.path.join(file_dir, 'examples')

zkay_interface_file = os.path.join(os.path.dirname(os.path.dirname(file_dir)), 'zkay_interface/zkay_tool.py')
node_modules_example_path = os.path.join(os.path.dirname(file_dir), 'node_modules_example')

def run_benchmark(baseline_type: Enum, compile: bool, run: bool, disable_verification: bool=False, clean: bool=False, node_clean: bool=False):
    for dirname in os.listdir(base_dir):
    # dirname = 'MPC'
        p = os.path.join(base_dir, dirname)
        if os.path.isdir(p):
            zkay_files = []
            for filename in os.listdir(p):
                if filename.endswith(('.sol', '.zkay')) and 'transformed' not in filename and 'original' not in filename:
                    file = os.path.join(p, filename)
                    zkay_files.append(file)
        # and 'original' in filename

            # transform and compile zkay files
            for zkay_file in zkay_files:

                out_dir = os.path.join(p, 'compiled')

                if clean and os.path.exists(out_dir):
                    shutil.rmtree(out_dir)
                os.makedirs(out_dir, exist_ok=True)

                if compile:
                    compile_args = f"--verbosity 0 --opt-hash-threshold 0 -o '{out_dir}'"
                    if not disable_verification:
                        print(f'compiling {zkay_file}, at {datetime.datetime.utcnow()}')
                        os.system(f"python '{zkay_interface_file}' compile '{zkay_file}' {compile_args} --log --log-dir '{out_dir}'")
                    else:
                        print(f'compiling {zkay_file} with disabled verification, at {datetime.datetime.utcnow()}')
                        os.system(f"python '{zkay_interface_file}' compile '{zkay_file}' {compile_args} --disable-verification")



                    node_modules_dst = os.path.join(out_dir, 'node_modules')
                    if node_clean and os.path.exists(node_modules_dst):
                        shutil.rmtree(out_dir)
                    if not os.path.exists(node_modules_dst):
                        shutil.copytree(node_modules_example_path, node_modules_dst)

                if run:
                    scenario_file ='./scenario_baseline_ZKAPP.py'
                    log_name = 'log_ZKAPP'
                    if os.path.exists(scenario_file):
                        os.system(f"python '{scenario_file}' '{out_dir}' '{log_name}'")

def get_logging():
    for dirname in os.listdir(base_dir):
        baseline_dir = os.path.join(file_dir, 'baseline_examples')
        baseline_p = os.path.join(baseline_dir, dirname)
        if not os.path.exists(baseline_p):
            os.mkdir(baseline_p)

        p = os.path.join(base_dir, dirname)
        out_dir = os.path.join(p, 'compiled')
        for filename in os.listdir(out_dir):
            if filename in ['compile_data.log', 'log_data.log', 'log_no_verification_data.log']:
                file = os.path.join(out_dir, filename)
                target = os.path.join(baseline_p, 'compiled')
                if not os.path.exists(target):
                    os.mkdir(target)
                shutil.copy(file, target)

        out_dir = os.path.join(p, 'compiled_original')
        for filename in os.listdir(out_dir):
            if filename in ['compile_data.log', 'log_data.log', 'log_no_verification_data.log']:
                file = os.path.join(out_dir, filename)
                target = os.path.join(baseline_p, 'compiled_original')
                if not os.path.exists(target):
                    os.mkdir(target)
                shutil.copy(file, target)

#get_logging()
#run_benchmark(baseline_type=BaselineType.MIGRATE, compile=True, run=True)
#run_benchmark(baseline_type=BaselineType.PROXY, compile=True, run=True)
# run_benchmark(baseline_type=BaselineType.TOOL, compile=True, run=False)
run_benchmark(baseline_type=BaselineType.TOOL, compile=True, run=True)