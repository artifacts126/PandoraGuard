#!/usr/bin/env python3
import sys
from zkay.zkay_frontend import transaction_benchmark_ctx
from dynamiczk.transform_zkay_for_consistency.params_transform import get_all_params_to_upgrade, \
	get_all_values_to_upgrade
import pickle, os
from dynamiczk.zkay_interface import zkay_tool
zkay_tool.enable_proxy = True
# Scenario
with transaction_benchmark_ctx(sys.argv[1], log_filename=sys.argv[2]) as g:
	owner_addr, other_addr1, other_addr2, other_addr3, other_addr4, other_addr5= g.create_dummy_accounts(6)

	owner = g.deploy(user=owner_addr)
	other1 = g.connect(owner.address, user=other_addr1)
	other2 = g.connect(owner.address, user=other_addr2)
	other3 = g.connect(owner.address, user=other_addr3)
	other4 = g.connect(owner.address, user=other_addr4)
	other5 = g.connect(owner.address, user=other_addr5)

	owner.initialize()

	owner.set_secret(2)

	other1.foo(1)
	other2.foo(2)
	other3.foo(3)
	other4.foo(4)
	other5.foo(5)
	# owner.show_result()

	with open(os.path.join(os.path.dirname(sys.argv[1]), 'params.pkl'), 'wb') as file:
		pickle.dump(list(get_all_params_to_upgrade([owner, other1, other2, other3, other4, other5])), file)

with transaction_benchmark_ctx(sys.argv[3], log_filename=sys.argv[4]) as g:
	get_all_values_to_upgrade(sys.argv[3])
	owner = g.deploy(user=owner_addr)

	owner.consistency_transformation()
	owner.set_secret(1)