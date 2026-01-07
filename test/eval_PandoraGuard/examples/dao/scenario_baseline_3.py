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
	admin_addr, user_addr = g.create_dummy_accounts(2)

	admin = g.deploy(user=admin_addr)
	user = g.connect(admin.address, user=user_addr)

	admin.initialize()
	admin.fund(wei_amount=1000)
	user.fund(wei_amount=1000)

	admin.buy_votes(800)
	user.buy_votes(800)

	admin.start(100)
	user.dao(100)



	with open(os.path.join(os.path.dirname(sys.argv[1]), 'params.pkl'), 'wb') as file:
		pickle.dump(list(get_all_params_to_upgrade([admin, user])), file)


with transaction_benchmark_ctx(sys.argv[3], log_filename=sys.argv[4]) as g:
	get_all_values_to_upgrade(sys.argv[3])
	admin = g.deploy(user=admin_addr)
	user = g.connect(admin.address, user=user_addr)

	admin.consistency_transformation()

	admin.buy_votes(76)
	admin.start(128)
	admin.set_target(10, 100, 5)

	user.buy_votes(32)
	user.dao(4)

