###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:42:00 06-Jan-2026   ##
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


class SharedProd(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'SharedProd')
        self.state.decl("owner", AddressValue)
        self.state.decl("secret", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("secret_result", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("public_result", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> SharedProd:
        c = SharedProd(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> SharedProd:
        c = SharedProd(project_dir, AddressValue(user))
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
                    self.state["owner"] = msg.sender
                ## END Simulate body

                if zk__is_ext:
                    # Deploy contract
                    self.api.deploy(actual_params, [])
    constructor._can_be_external = True

    def set_secret(self, x: int):
        with self._function_ctx(2, name='set_secret') as zk__is_ext:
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
                actual_params = [x]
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
                    zk__in[2:6] = x[0:4]
                    # }

                    # Call internal function
                    self._zk__set_secret(x)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('set_secret', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('set_secret', actual_params, [True, False, False])
    set_secret._can_be_external = True

    def _zk__set_secret(self, x: CipherValue):
        with self._function_ctx() as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            ## BEGIN Simulate body
            with self._scope():
                if not (msg.sender == self.state["owner"]):
                    raise RequireException("require(me == owner) failed")
                self.state["secret"] = x
            ## END Simulate body
    _zk__set_secret._can_be_external = False

    def foo(self, x: int):
        with self._function_ctx(5, name='foo') as zk__is_ext:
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
                actual_params = [x]
                zk__out: List[int] = [0 for _ in range(4)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 4):
                        raise RequireException("require(zk__out.length == 4) failed")
                    zk__in: List[int] = [0 for _ in range(16)]

                    # Request static public keys
                    # {
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(self.state["owner"])
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[2:4] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[4:8] = x[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__foo, x, zk__in, 8, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('foo', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('foo', actual_params, [True, False, False])
    foo._can_be_external = True

    def _zk__foo(self, x: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(3) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_rnd': RandomnessValue(crypto_backend="elgamal"), 'secret1_plain_x': int(), 'zk__in1_cipher_x_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 4) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 4 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 8) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 8 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher_secret': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher_x': CipherValue(crypto_backend="elgamal"),
                }

                # secret_result[me] = secret * reveal(x, owner);
                # {
                zk__data["zk__in0_cipher_secret"] = self.state["secret"]
                zk__data["zk__in1_cipher_x"] = x
                zk__priv["secret1_plain_x"], zk__priv["zk__in1_cipher_x_R"] = self.api.dec(zk__data["zk__in1_cipher_x"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_cipher"] = self.api.do_rerand(self.api.do_homomorphic_op('*', 'elgamal', self.state["owner"], zk__data["zk__in0_cipher_secret"], zk__priv["secret1_plain_x"]), 'elgamal', self.state["owner"], zk__priv, 'secret0_rnd')

                self.state["secret_result", msg.sender] = zk__data["zk__out0_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_secret"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_x"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 4] = self.api.serialize_circuit_outputs(zk__data, [0])
            self.api.serialize_private_inputs(zk__priv, [0, 32, 0])
    _zk__foo._can_be_external = False

    def show_result(self, target: str):
        with self._function_ctx(2, name='show_result') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                target = AddressValue(target)

                actual_params = [target]
                zk__out: List[int] = [0 for _ in range(1)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 1):
                        raise RequireException("require(zk__out.length == 1) failed")
                    zk__in: List[int] = [0 for _ in range(6)]

                    # Request static public keys
                    # {
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__show_result, target, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('show_result', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('show_result', actual_params, [False, False, False])
    show_result._can_be_external = True

    def _zk__show_result(self, target: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(2) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 1) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 1 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 4) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 4 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': int(), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender == self.state["owner"]):
                    raise RequireException("require(me == owner) failed")
                # public_result[target] = reveal(secret_result[target], all);
                # {
                zk__data["zk__in0_cipher"] = self.state["secret_result", target]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = uint32(zk__priv["secret0_plain"])

                self.state["public_result", target] = zk__data["zk__out0_plain"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 1] = self.api.serialize_circuit_outputs(zk__data, [32])
            self.api.serialize_private_inputs(zk__priv, [32, 0])
    _zk__show_result._can_be_external = False


def deploy(*, user: Union[None, bytes, str] = None) -> SharedProd:
    user = me if user is None else user
    return SharedProd.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> SharedProd:
    user = me if user is None else user
    return SharedProd.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], SharedProd, 'SharedProd')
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
