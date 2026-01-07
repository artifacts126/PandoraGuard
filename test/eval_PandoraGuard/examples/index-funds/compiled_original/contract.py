###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 15:18:14 06-Jan-2026   ##
###########################################
from __future__ import annotations

import os
from enum import IntEnum
from typing import Dict, List, Tuple, Optional, Union, Any

from zkay import my_logging
from zkay.transaction.types import CipherValue, AddressValue, RandomnessValue, PublicKeyValue
from zkay.transaction.offchain import bn128_scalar_field, ContractSimulator, RequireException
from zkay.transaction.int_casts import *
from zkay.transaction.solidity_math import *
from zkay.utils.timer import time_measure

me = None


class IndexFunds(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'IndexFunds')
        self.state.decl("stocks_in_funds", uint32)
        self.state.decl("stock_price", uint32)
        self.state.decl("current_funds_price", uint32)
        self.state.decl("balance", uint32)
        self.state.decl("shares", uint32)
        self.state.decl("min_transaction_unit", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> IndexFunds:
        c = IndexFunds(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> IndexFunds:
        c = IndexFunds(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def add_stocks_to_funds(self, stock: AddressValue, amount: int, initial_price: int):
        with self._function_ctx(name='add_stocks_to_funds') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    stock = AddressValue(stock)

                actual_params = [stock, amount, initial_price]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["stocks_in_funds", stock] == 0):
                        raise RequireException("require(stocks_in_funds[stock] == 0) failed")
                    self.state["stocks_in_funds", stock] = amount
                    self.state["stock_price", stock] = initial_price
                    self.state["current_funds_price"] = uint32(self.state["current_funds_price"] + uint32(amount * initial_price))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('add_stocks_to_funds', actual_params, [False, False, False])
    add_stocks_to_funds._can_be_external = True

    def pay_into(self, *, wei_amount: int = 0):
        with self._function_ctx(wei_amount=wei_amount, name='pay_into') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] + uint32(msg.value))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('pay_into', actual_params, [], wei_amount=wei_amount)
    pay_into._can_be_external = True

    def pay_forward(self, value: int, to: AddressValue):
        with self._function_ctx(name='pay_forward') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    to = AddressValue(to)

                actual_params = [value, to]

                ## BEGIN Simulate body
                with self._scope():
                    if not (value <= self.state["balance", msg.sender]):
                        raise RequireException("require(value <= balance[me]) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - value)
                    self.state["balance", to] = uint32(self.state["balance", to] + value)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('pay_forward', actual_params, [False, False])
    pay_forward._can_be_external = True

    def pay_out(self, val: int):
        with self._function_ctx(name='pay_out') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["balance", msg.sender] >= val):
                        raise RequireException("require(balance[me] >= val) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - val)
                    msg.sender.transfer(val)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('pay_out', actual_params, [False])
    pay_out._can_be_external = True

    def transaction_unit(self, value: int):
        with self._function_ctx(name='transaction_unit') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [value]

                ## BEGIN Simulate body
                with self._scope():
                    self.state["min_transaction_unit", msg.sender] = value
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('transaction_unit', actual_params, [False])
    transaction_unit._can_be_external = True

    def buy_shares(self, stock: AddressValue, num_units: int):
        with self._function_ctx(name='buy_shares') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    stock = AddressValue(stock)

                actual_params = [stock, num_units]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["balance", msg.sender] >= uint32(uint32(num_units * self.state["min_transaction_unit", msg.sender]) * self.state["current_funds_price"])):
                        raise RequireException("require(balance[me] >= num_units * min_transaction_unit[me] * current_funds_price) failed")
                    self.state["shares", stock, msg.sender] = uint32(self.state["shares", stock, msg.sender] + uint32(num_units * self.state["min_transaction_unit", msg.sender]))
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - uint32(uint32(num_units * self.state["min_transaction_unit", msg.sender]) * self.state["current_funds_price"]))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('buy_shares', actual_params, [False, False])
    buy_shares._can_be_external = True

    def sell_shares(self, stock: AddressValue, num_units: int):
        with self._function_ctx(name='sell_shares') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    stock = AddressValue(stock)

                actual_params = [stock, num_units]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["shares", stock, msg.sender] >= uint32(num_units * self.state["min_transaction_unit", msg.sender])):
                        raise RequireException("require(shares[stock][me] >= num_units * min_transaction_unit[me]) failed")
                    self.state["shares", stock, msg.sender] = uint32(self.state["shares", stock, msg.sender] - uint32(num_units * self.state["min_transaction_unit", msg.sender]))
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] + uint32(uint32(num_units * self.state["min_transaction_unit", msg.sender]) * self.state["current_funds_price"]))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('sell_shares', actual_params, [False, False])
    sell_shares._can_be_external = True

    def report_new_stock_price(self, new_price: int, *, wei_amount: int = 0):
        with self._function_ctx(wei_amount=wei_amount, name='report_new_stock_price') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [new_price]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["stocks_in_funds", msg.sender] > 0):
                        raise RequireException("require(stocks_in_funds[me] > 0) failed")
                    self.locals.decl("old_price", self.state["stock_price", msg.sender])
                    self.state["stock_price", msg.sender] = new_price
                    self.state["current_funds_price"] = uint32(uint32(self.state["current_funds_price"] - uint32(self.locals["old_price"] * self.state["stocks_in_funds", msg.sender])) + uint32(new_price * self.state["stocks_in_funds", msg.sender]))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('report_new_stock_price', actual_params, [False], wei_amount=wei_amount)
    report_new_stock_price._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> IndexFunds:
    user = me if user is None else user
    return IndexFunds.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> IndexFunds:
    user = me if user is None else user
    return IndexFunds.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], IndexFunds, 'IndexFunds')
    else:
        import builtins
        builtins.help(val)


if __name__ == '__main__':
    ContractSimulator.use_config_from_manifest(os.path.dirname(os.path.realpath(__file__)))
    me = ContractSimulator.default_address()
    if me is not None:
        me = me.val
    import code
    code.interact(local=globals())
