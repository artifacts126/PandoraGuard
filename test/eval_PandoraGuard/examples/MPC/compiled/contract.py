###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:42:29 06-Jan-2026   ##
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


class MPC(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'MPC')
        self.state.decl("receiver", AddressValue)
        self.state.decl("vec", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("offset", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("result", uint32, cipher=True, crypto_backend="elgamal")

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> MPC:
        c = MPC(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> MPC:
        c = MPC(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.constructor()
        return c

    def constructor(self):
        with self._function_ctx(name='constructor') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["receiver"] = msg.sender
                ## END Simulate body

                if zk__is_ext:
                    # Deploy contract
                    self.api.deploy(actual_params, [])
    constructor._can_be_external = True

    def set_entry(self, val: int, os_zalt: int):
        with self._function_ctx(4, name='set_entry') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'val': int(), 'val_R': RandomnessValue(crypto_backend="elgamal"), 'os': int(), 'os_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["val"] = val
                val, zk__priv["val_R"] = self.api.enc(zk__priv["val"], crypto_backend="elgamal")
                zk__priv["os"] = os_zalt
                os_zalt, zk__priv["os_R"] = self.api.enc(zk__priv["os"], crypto_backend="elgamal")
                actual_params = [val, os_zalt]
                zk__out: List[int] = [0 for _ in range(0)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 0):
                        raise RequireException("require(zk__out.length == 0) failed")
                    zk__in: List[int] = [0 for _ in range(10)]

                    # Request static public keys
                    # {
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = val[0:4]
                    zk__in[6:10] = os_zalt[0:4]
                    # }

                    # Call internal function
                    self._zk__set_entry(val, os_zalt)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0])

                #Generate proof
                proof = self.api.gen_proof('set_entry', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('set_entry', actual_params, [True, True, False, False])
    set_entry._can_be_external = True

    def _zk__set_entry(self, val: CipherValue, os_zalt: CipherValue):
        with self._function_ctx() as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            ## BEGIN Simulate body
            with self._scope():
                if not (msg.sender == self.state["receiver"]):
                    raise RequireException("require(me == receiver) failed")
                self.state["vec"] = val
                self.state["offset"] = os_zalt
            ## END Simulate body
    _zk__set_entry._can_be_external = False

    def compute(self, index: int, x: int):
        with self._function_ctx(5, name='compute') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'x': int(), 'x_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["x"] = x
                x, zk__priv["x_R"] = self.api.enc(zk__priv["x"], crypto_backend="elgamal")
                actual_params = [index, x]
                zk__out: List[int] = [0 for _ in range(4)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 4):
                        raise RequireException("require(zk__out.length == 4) failed")
                    zk__in: List[int] = [0 for _ in range(21)]

                    # Request static public keys
                    # {
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(self.state["receiver"])
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[2:4] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[4:8] = x[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__compute, index, x, zk__in, 8, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('compute', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('compute', actual_params, [False, True, False, False])
    compute._can_be_external = True

    def _zk__compute(self, index: int, x: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(3) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_rnd': RandomnessValue(crypto_backend="elgamal"), 'secret1_plain_x': int(), 'zk__in3_cipher_x_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 4) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 4 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 13) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 13 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher_vec': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher_offset': CipherValue(crypto_backend="elgamal"), 'zk__in2_plain_index': int(),
                    'zk__in3_cipher_x': CipherValue(crypto_backend="elgamal"),
                }

                if not (index >= 0 and index <= 9):
                    raise RequireException("require(index >= 0 && index <= 9) failed")
                # result[index] = (vec + offset * index) * reveal(x, receiver);
                # {
                zk__data["zk__in0_cipher_vec"] = self.state["vec"]
                zk__data["zk__in1_cipher_offset"] = self.state["offset"]
                zk__data["zk__in2_plain_index"] = index
                zk__data["zk__in3_cipher_x"] = x
                zk__priv["secret1_plain_x"], zk__priv["zk__in3_cipher_x_R"] = self.api.dec(zk__data["zk__in3_cipher_x"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_cipher"] = self.api.do_rerand(self.api.do_homomorphic_op('*', 'elgamal', self.state["receiver"], (self.api.do_homomorphic_op('+', 'elgamal', self.state["receiver"], zk__data["zk__in0_cipher_vec"], self.api.do_homomorphic_op('*', 'elgamal', self.state["receiver"], zk__data["zk__in1_cipher_offset"], zk__data["zk__in2_plain_index"]))), zk__priv["secret1_plain_x"]), 'elgamal', self.state["receiver"], zk__priv, 'secret0_rnd')

                self.state["result", index] = zk__data["zk__out0_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_vec"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_offset"][0:4]
                zk__in[uint256(zk__in_start_idx + 8)] = uint256(zk__data["zk__in2_plain_index"])
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 13] = zk__data["zk__in3_cipher_x"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 4] = self.api.serialize_circuit_outputs(zk__data, [0])
            self.api.serialize_private_inputs(zk__priv, [0, 32, 0])
    _zk__compute._can_be_external = False


def deploy(*, user: Union[None, bytes, str] = None) -> MPC:
    user = me if user is None else user
    return MPC.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> MPC:
    user = me if user is None else user
    return MPC.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], MPC, 'MPC')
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
