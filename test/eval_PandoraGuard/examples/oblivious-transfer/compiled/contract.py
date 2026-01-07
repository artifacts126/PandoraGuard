###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:42:44 06-Jan-2026   ##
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


class ObliviousTransfer(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'ObliviousTransfer')
        self.state.decl("receiver", AddressValue)
        self.state.decl("b1", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("b2", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("result", uint32, cipher=True, crypto_backend="elgamal")

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> ObliviousTransfer:
        c = ObliviousTransfer(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> ObliviousTransfer:
        c = ObliviousTransfer(project_dir, AddressValue(user))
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

    def prepare(self, s1: int, s2: int):
        with self._function_ctx(8, name='prepare') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    's1': int(), 's1_R': RandomnessValue(crypto_backend="elgamal"), 's2': int(), 's2_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["s1"] = s1
                s1, zk__priv["s1_R"] = self.api.enc(zk__priv["s1"], crypto_backend="elgamal")
                zk__priv["s2"] = s2
                s2, zk__priv["s2_R"] = self.api.enc(zk__priv["s2"], crypto_backend="elgamal")
                actual_params = [s1, s2]
                zk__out: List[int] = [0 for _ in range(1)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 1):
                        raise RequireException("require(zk__out.length == 1) failed")
                    zk__in: List[int] = [0 for _ in range(18)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = s1[0:4]
                    zk__in[6:10] = s2[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(4, self._zk__prepare, s1, s2, zk__in, 10, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0])

                #Generate proof
                proof = self.api.gen_proof('prepare', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('prepare', actual_params, [True, True, False, False])
    prepare._can_be_external = True

    def _zk__prepare(self, s1: CipherValue, s2: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(4) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_s1': int(), 'zk__in0_cipher_s1_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_s2': int(), 'zk__in1_cipher_s2_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 1) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 1 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 8) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 8 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__in0_cipher_s1': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher_s2': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender == self.state["receiver"]):
                    raise RequireException("require(me == receiver) failed")
                # require(reveal((unhom(s1) == reveal(1, me) && unhom(s2) == reveal(0, me)) || (unhom(s1) == reveal(0, me) && unhom(s2) == reveal(1, me)), all));
                # {
                zk__data["zk__in0_cipher_s1"] = s1
                zk__priv["secret0_plain_s1"], zk__priv["zk__in0_cipher_s1_R"] = self.api.dec(zk__data["zk__in0_cipher_s1"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher_s2"] = s2
                zk__priv["secret2_plain_s2"], zk__priv["zk__in1_cipher_s2_R"] = self.api.dec(zk__data["zk__in1_cipher_s2"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool((zk__priv["secret0_plain_s1"] == uint32(1) and zk__priv["secret2_plain_s2"] == uint32(0)) or (zk__priv["secret0_plain_s1"] == uint32(0) and zk__priv["secret2_plain_s2"] == uint32(1)))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal((s1 == 1 && s2 == 0) || (s1 == 0 && s2 == 1), all)) failed")
                # }

                self.state["b1"] = s1
                self.state["b2"] = s2

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_s1"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_s2"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 1] = self.api.serialize_circuit_outputs(zk__data, [1])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0])
    _zk__prepare._can_be_external = False

    def send(self, index: int, x1: int, x2: int):
        with self._function_ctx(10, name='send') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'x1': int(), 'x1_R': RandomnessValue(crypto_backend="elgamal"), 'x2': int(), 'x2_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["x1"] = x1
                x1, zk__priv["x1_R"] = self.api.enc(zk__priv["x1"], crypto_backend="elgamal")
                zk__priv["x2"] = x2
                x2, zk__priv["x2_R"] = self.api.enc(zk__priv["x2"], crypto_backend="elgamal")
                actual_params = [index, x1, x2]
                zk__out: List[int] = [0 for _ in range(4)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 4):
                        raise RequireException("require(zk__out.length == 4) failed")
                    zk__in: List[int] = [0 for _ in range(28)]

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
                    zk__in[4:8] = x1[0:4]
                    zk__in[8:12] = x2[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(4, self._zk__send, index, x1, x2, zk__in, 12, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0])

                #Generate proof
                proof = self.api.gen_proof('send', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('send', actual_params, [False, True, True, False, False])
    send._can_be_external = True

    def _zk__send(self, index: int, x1: CipherValue, x2: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_rnd': RandomnessValue(crypto_backend="elgamal"), 'secret1_plain_x1': int(), 'zk__in1_cipher_x1_R': RandomnessValue(crypto_backend="elgamal"), 'secret3_rnd': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain_x2': int(), 'zk__in3_cipher_x2_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 4) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 4 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 16) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 16 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher_b1': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher_x1': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher_b2': CipherValue(crypto_backend="elgamal"),
                    'zk__in3_cipher_x2': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender != self.state["receiver"]):
                    raise RequireException("require(me != receiver) failed")
                if not (index >= 0 and index <= 4):
                    raise RequireException("require(index >= 0 && index <= 4) failed")
                # result[index] = b1 * reveal(x1, receiver) + b2 * reveal(x2, receiver);
                # {
                zk__data["zk__in0_cipher_b1"] = self.state["b1"]
                zk__data["zk__in1_cipher_x1"] = x1
                zk__priv["secret1_plain_x1"], zk__priv["zk__in1_cipher_x1_R"] = self.api.dec(zk__data["zk__in1_cipher_x1"], uint32, crypto_backend="elgamal")
                zk__data["zk__in2_cipher_b2"] = self.state["b2"]
                zk__data["zk__in3_cipher_x2"] = x2
                zk__priv["secret4_plain_x2"], zk__priv["zk__in3_cipher_x2_R"] = self.api.dec(zk__data["zk__in3_cipher_x2"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', self.state["receiver"], self.api.do_rerand(self.api.do_homomorphic_op('*', 'elgamal', self.state["receiver"], zk__data["zk__in0_cipher_b1"], zk__priv["secret1_plain_x1"]), 'elgamal', self.state["receiver"], zk__priv, 'secret0_rnd'), self.api.do_rerand(self.api.do_homomorphic_op('*', 'elgamal', self.state["receiver"], zk__data["zk__in2_cipher_b2"], zk__priv["secret4_plain_x2"]), 'elgamal', self.state["receiver"], zk__priv, 'secret3_rnd'))

                self.state["result", index] = zk__data["zk__out0_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_b1"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_x1"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher_b2"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 16] = zk__data["zk__in3_cipher_x2"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 4] = self.api.serialize_circuit_outputs(zk__data, [0])
            self.api.serialize_private_inputs(zk__priv, [0, 32, 0, 0, 32, 0])
    _zk__send._can_be_external = False


def deploy(*, user: Union[None, bytes, str] = None) -> ObliviousTransfer:
    user = me if user is None else user
    return ObliviousTransfer.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> ObliviousTransfer:
    user = me if user is None else user
    return ObliviousTransfer.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], ObliviousTransfer, 'ObliviousTransfer')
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
