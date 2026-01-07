###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:42:34 06-Jan-2026   ##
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
        self.state.decl("balance", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("shares", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("min_transaction_unit", uint32, cipher=True, crypto_backend="elgamal")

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
                    self.state["current_funds_price"] += uint32(amount * initial_price)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('add_stocks_to_funds', actual_params, [False, False, False])
    add_stocks_to_funds._can_be_external = True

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

    def pay_into(self, *, wei_amount: int = 0):
        with self._function_ctx(3, wei_amount=wei_amount, name='pay_into') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []
                zk__out: List[int] = [0 for _ in range(4)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 4):
                        raise RequireException("require(zk__out.length == 4) failed")
                    zk__in: List[int] = [0 for _ in range(7)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__pay_into, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('pay_into', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('pay_into', actual_params, [False, False], wei_amount=wei_amount)
    pay_into._can_be_external = True

    def _zk__pay_into(self, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(3) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 4) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 4 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 5) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 5 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_plain': int(),
                }

                # balance[me] = addhom(unhom(balance[me]) + reveal(uint32(msg.value), me));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_plain"] = uint32(msg.value)
                zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(uint32(zk__priv["secret0_plain"] + zk__data["zk__in1_plain"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out0_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 4)] = uint256(zk__data["zk__in1_plain"])
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 4] = self.api.serialize_circuit_outputs(zk__data, [0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 0])
    _zk__pay_into._can_be_external = False

    def pay_forward(self, value: int, to: str):
        with self._function_ctx(10, name='pay_forward') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'value': int(), 'value_R': RandomnessValue(crypto_backend="elgamal"),
                }

                to = AddressValue(to)

                # Encrypt parameters
                zk__priv["value"] = value
                value, zk__priv["value_R"] = self.api.enc(zk__priv["value"], crypto_backend="elgamal")
                actual_params = [value, to]
                zk__out: List[int] = [0 for _ in range(13)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 13):
                        raise RequireException("require(zk__out.length == 13) failed")
                    zk__in: List[int] = [0 for _ in range(24)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = value[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__pay_forward, value, to, zk__in, 6, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('pay_forward', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('pay_forward', actual_params, [True, False, False, False])
    pay_forward._can_be_external = True

    def _zk__pay_forward(self, value: CipherValue, to: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(8) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_value': int(), 'zk__in0_cipher_value_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_value_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 13) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 13 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 18) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 18 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher_value': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in0_cipher_value': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_key_to': PublicKeyValue(crypto_backend="elgamal"),
                    'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(value) <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_cipher_value"] = value
                zk__priv["secret0_plain_value"], zk__priv["zk__in0_cipher_value_R"] = self.api.dec(zk__data["zk__in0_cipher_value"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain_value"]) <= self.api.range_checked(zk__priv["secret2_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(value <= balance[me], all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - unhom(value));
                # {
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__priv["secret0_plain_value"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # balance[to] = balance[to] + reveal(value, to);
                # {
                zk__data["zk__in3_key_to"] = self.api.get_keystore("elgamal").getPk(to)
                zk__data["zk__in4_cipher"] = self.state["balance", to]
                zk__data["zk__out2_cipher_value"], zk__priv["zk__out2_cipher_value_R"] = self.api.enc(zk__priv["secret0_plain_value"], to, crypto_backend="elgamal")

                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', to, zk__data["zk__in4_cipher"], zk__data["zk__out2_cipher_value"])

                self.state["balance", to] = zk__data["zk__out3_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_value"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 14] = zk__data["zk__in3_key_to"][0:2]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 18] = zk__data["zk__in4_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 13] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 0, 0])
    _zk__pay_forward._can_be_external = False

    def pay_out(self, val: int):
        with self._function_ctx(5, name='pay_out') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]
                zk__out: List[int] = [0 for _ in range(5)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 5):
                        raise RequireException("require(zk__out.length == 5) failed")
                    zk__in: List[int] = [0 for _ in range(11)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__pay_out, val, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('pay_out', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('pay_out', actual_params, [False, False, False])
    pay_out._can_be_external = True

    def _zk__pay_out(self, val: int, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(5) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 5) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 5 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 9) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 9 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_plain_val': int(),
                    'zk__in2_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(balance[me]) >= reveal(val, me), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_plain_val"] = val
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain"]) >= self.api.range_checked(zk__data["zk__in1_plain_val"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(balance[me] >= val, all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - reveal(val, me));
                # {
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret2_plain"] - zk__data["zk__in1_plain_val"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                msg.sender.transfer(val)

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 4)] = uint256(zk__data["zk__in1_plain_val"])
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 9] = zk__data["zk__in2_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 5] = self.api.serialize_circuit_outputs(zk__data, [1, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0])
    _zk__pay_out._can_be_external = False

    def transaction_unit(self, value: int):
        with self._function_ctx(2, name='transaction_unit') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'value': int(), 'value_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["value"] = value
                value, zk__priv["value_R"] = self.api.enc(zk__priv["value"], crypto_backend="elgamal")
                actual_params = [value]
                zk__out: List[int] = [0 for _ in range(0)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 0):
                        raise RequireException("require(zk__out.length == 0) failed")
                    zk__in: List[int] = [0 for _ in range(6)]

                    # Request static public keys
                    # {
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = value[0:4]
                    # }

                    # Call internal function
                    self._zk__transaction_unit(value)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('transaction_unit', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('transaction_unit', actual_params, [True, False, False])
    transaction_unit._can_be_external = True

    def _zk__transaction_unit(self, value: CipherValue):
        with self._function_ctx() as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            ## BEGIN Simulate body
            with self._scope():
                self.state["min_transaction_unit", msg.sender] = value
            ## END Simulate body
    _zk__transaction_unit._can_be_external = False

    def buy_shares(self, stock: str, num_units: int):
        with self._function_ctx(14, name='buy_shares') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                stock = AddressValue(stock)

                actual_params = [stock, num_units]
                zk__out: List[int] = [0 for _ in range(9)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 9):
                        raise RequireException("require(zk__out.length == 9) failed")
                    zk__in: List[int] = [0 for _ in range(28)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__buy_shares, stock, num_units, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('buy_shares', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('buy_shares', actual_params, [False, False, False, False])
    buy_shares._can_be_external = True

    def _zk__buy_shares(self, stock: AddressValue, num_units: int, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(14) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in4_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret6_plain': int(), 'zk__in5_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret9_plain': int(), 'zk__in6_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret11_plain': int(),
                'zk__in7_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 9) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 9 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 26) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 26 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in1_plain_num_units': int(), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_plain_current_funds_price': int(), 'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in5_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in6_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in7_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(balance[me]) >= reveal(num_units, me) * unhom(min_transaction_unit[me]) * reveal(current_funds_price, me), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_plain_num_units"] = num_units
                zk__data["zk__in2_cipher"] = self.state["min_transaction_unit", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in3_plain_current_funds_price"] = self.state["current_funds_price"]
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain"]) >= self.api.range_checked(uint32(uint32(zk__data["zk__in1_plain_num_units"] * zk__priv["secret2_plain"]) * zk__data["zk__in3_plain_current_funds_price"])))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(balance[me] >= num_units * min_transaction_unit[me] * current_funds_price, all)) failed")
                # }

                # shares[stock][me] = addhom(unhom(shares[stock][me]) + reveal(num_units, me) * unhom(min_transaction_unit[me]));
                # {
                zk__data["zk__in4_cipher"] = self.state["shares", stock, msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in4_cipher_R"] = self.api.dec(zk__data["zk__in4_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in5_cipher"] = self.state["min_transaction_unit", msg.sender]
                zk__priv["secret6_plain"], zk__priv["zk__in5_cipher_R"] = self.api.dec(zk__data["zk__in5_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] + uint32(zk__data["zk__in1_plain_num_units"] * zk__priv["secret6_plain"])), msg.sender, crypto_backend="elgamal")

                self.state["shares", stock, msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # balance[me] = addhom(unhom(balance[me]) - reveal(num_units, me) * unhom(min_transaction_unit[me]) * reveal(current_funds_price, me));
                # {
                zk__data["zk__in6_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret9_plain"], zk__priv["zk__in6_cipher_R"] = self.api.dec(zk__data["zk__in6_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in7_cipher"] = self.state["min_transaction_unit", msg.sender]
                zk__priv["secret11_plain"], zk__priv["zk__in7_cipher_R"] = self.api.dec(zk__data["zk__in7_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(zk__priv["secret9_plain"] - uint32(uint32(zk__data["zk__in1_plain_num_units"] * zk__priv["secret11_plain"]) * zk__data["zk__in3_plain_current_funds_price"])), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 4)] = uint256(zk__data["zk__in1_plain_num_units"])
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 9] = zk__data["zk__in2_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 9)] = uint256(zk__data["zk__in3_plain_current_funds_price"])
                zk__in[zk__in_start_idx + 10:zk__in_start_idx + 14] = zk__data["zk__in4_cipher"][0:4]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 18] = zk__data["zk__in5_cipher"][0:4]
                zk__in[zk__in_start_idx + 18:zk__in_start_idx + 22] = zk__data["zk__in6_cipher"][0:4]
                zk__in[zk__in_start_idx + 22:zk__in_start_idx + 26] = zk__data["zk__in7_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 9] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 32, 0, 0, 32, 0, 32, 0, 0])
    _zk__buy_shares._can_be_external = False

    def sell_shares(self, stock: str, num_units: int):
        with self._function_ctx(14, name='sell_shares') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                stock = AddressValue(stock)

                actual_params = [stock, num_units]
                zk__out: List[int] = [0 for _ in range(9)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 9):
                        raise RequireException("require(zk__out.length == 9) failed")
                    zk__in: List[int] = [0 for _ in range(28)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__sell_shares, stock, num_units, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('sell_shares', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('sell_shares', actual_params, [False, False, False, False])
    sell_shares._can_be_external = True

    def _zk__sell_shares(self, stock: AddressValue, num_units: int, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(14) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in3_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret6_plain': int(), 'zk__in4_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret9_plain': int(), 'zk__in5_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret11_plain': int(),
                'zk__in6_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 9) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 9 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 26) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 26 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in1_plain_num_units': int(), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in5_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in6_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in7_plain_current_funds_price': int(),
                }

                # require(reveal(unhom(shares[stock][me]) >= reveal(num_units, me) * unhom(min_transaction_unit[me]), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["shares", stock, msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_plain_num_units"] = num_units
                zk__data["zk__in2_cipher"] = self.state["min_transaction_unit", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain"]) >= self.api.range_checked(uint32(zk__data["zk__in1_plain_num_units"] * zk__priv["secret2_plain"])))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(shares[stock][me] >= num_units * min_transaction_unit[me], all)) failed")
                # }

                # shares[stock][me] = addhom(unhom(shares[stock][me]) - reveal(num_units, me) * unhom(min_transaction_unit[me]));
                # {
                zk__data["zk__in3_cipher"] = self.state["shares", stock, msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in3_cipher_R"] = self.api.dec(zk__data["zk__in3_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in4_cipher"] = self.state["min_transaction_unit", msg.sender]
                zk__priv["secret6_plain"], zk__priv["zk__in4_cipher_R"] = self.api.dec(zk__data["zk__in4_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - uint32(zk__data["zk__in1_plain_num_units"] * zk__priv["secret6_plain"])), msg.sender, crypto_backend="elgamal")

                self.state["shares", stock, msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # balance[me] = addhom(unhom(balance[me]) + reveal(num_units, me) * unhom(min_transaction_unit[me]) * reveal(current_funds_price, me));
                # {
                zk__data["zk__in5_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret9_plain"], zk__priv["zk__in5_cipher_R"] = self.api.dec(zk__data["zk__in5_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in6_cipher"] = self.state["min_transaction_unit", msg.sender]
                zk__priv["secret11_plain"], zk__priv["zk__in6_cipher_R"] = self.api.dec(zk__data["zk__in6_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in7_plain_current_funds_price"] = self.state["current_funds_price"]
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(zk__priv["secret9_plain"] + uint32(uint32(zk__data["zk__in1_plain_num_units"] * zk__priv["secret11_plain"]) * zk__data["zk__in7_plain_current_funds_price"])), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 4)] = uint256(zk__data["zk__in1_plain_num_units"])
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 9] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 13] = zk__data["zk__in3_cipher"][0:4]
                zk__in[zk__in_start_idx + 13:zk__in_start_idx + 17] = zk__data["zk__in4_cipher"][0:4]
                zk__in[zk__in_start_idx + 17:zk__in_start_idx + 21] = zk__data["zk__in5_cipher"][0:4]
                zk__in[zk__in_start_idx + 21:zk__in_start_idx + 25] = zk__data["zk__in6_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 25)] = uint256(zk__data["zk__in7_plain_current_funds_price"])
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 9] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 32, 0, 0, 32, 0, 32, 0, 0])
    _zk__sell_shares._can_be_external = False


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
