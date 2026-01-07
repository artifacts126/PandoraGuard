###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:43:19 06-Jan-2026   ##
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


class Inheritance(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'Inheritance')
        self.state.decl("DAY", uint256)
        self.state.decl("timeUntilAssumedDead", uint256)
        self.state.decl("balance", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("total_inheritance_pledged", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("inheritance_pledged_recv", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("inheritance_pledged_send", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("last_seen", uint256)
        self.state.decl("_now", uint256)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Inheritance:
        c = Inheritance(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Inheritance:
        c = Inheritance(project_dir, AddressValue(user))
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
                    pass
                ## END Simulate body

                if zk__is_ext:
                    # Deploy contract
                    self.api.deploy(actual_params, [])
    constructor._can_be_external = True

    def keep_alive(self):
        with self._function_ctx(name='keep_alive') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["last_seen", msg.sender] = self.state["_now"]
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('keep_alive', actual_params, [])
    keep_alive._can_be_external = True

    def _test_advance_time(self):
        with self._function_ctx(name='_test_advance_time') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["_now"] += self.state["timeUntilAssumedDead"]
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('_test_advance_time', actual_params, [])
    _test_advance_time._can_be_external = True

    def buy(self, *, wei_amount: int = 0):
        with self._function_ctx(3, wei_amount=wei_amount, name='buy') as zk__is_ext:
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
                    self.api.call_fct(0, self._zk__buy, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('buy', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('buy', actual_params, [False, False], wei_amount=wei_amount)
    buy._can_be_external = True

    def _zk__buy(self, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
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

                self.keep_alive()

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 4)] = uint256(zk__data["zk__in1_plain"])
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 4] = self.api.serialize_circuit_outputs(zk__data, [0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 0])
    _zk__buy._can_be_external = False

    def sell(self, v: int):
        with self._function_ctx(7, name='sell') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [v]
                zk__out: List[int] = [0 for _ in range(5)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 5):
                        raise RequireException("require(zk__out.length == 5) failed")
                    zk__in: List[int] = [0 for _ in range(15)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__sell, v, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('sell', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('sell', actual_params, [False, False, False])
    sell._can_be_external = True

    def _zk__sell(self, v: int, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(7) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in3_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 5) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 5 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 13) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 13 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in2_plain_v': int(), 'zk__in3_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(balance[me]) - unhom(total_inheritance_pledged[me]) >= reveal(v, me), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher"] = self.state["total_inheritance_pledged", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in2_plain_v"] = v
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(uint32(zk__priv["secret0_plain"] - zk__priv["secret2_plain"])) >= self.api.range_checked(zk__data["zk__in2_plain_v"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(balance[me] - total_inheritance_pledged[me] >= v, all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - reveal(v, me));
                # {
                zk__data["zk__in3_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in3_cipher_R"] = self.api.dec(zk__data["zk__in3_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__data["zk__in2_plain_v"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                msg.sender.transfer(v)
                self.keep_alive()

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 8)] = uint256(zk__data["zk__in2_plain_v"])
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 13] = zk__data["zk__in3_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 5] = self.api.serialize_circuit_outputs(zk__data, [1, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 0])
    _zk__sell._can_be_external = False

    def transfer(self, v: int, receiver: str):
        with self._function_ctx(11, name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'v': int(),
                }

                receiver = AddressValue(receiver)

                # Encrypt parameters
                zk__priv["v"] = v
                v = CipherValue(self.api.enc(zk__priv["v"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [v, receiver]
                zk__out: List[int] = [0 for _ in range(13)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 13):
                        raise RequireException("require(zk__out.length == 13) failed")
                    zk__in: List[int] = [0 for _ in range(26)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[2:3] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[3:5] = v[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("v", CipherValue([v[0], v[1], zk__in[2]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__transfer, self.locals["v"], receiver, zk__in, 5, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32])

                #Generate proof
                proof = self.api.gen_proof('transfer', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('transfer', actual_params, [True, False, False, False])
    transfer._can_be_external = True

    def _zk__transfer(self, v: CipherValue, receiver: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(9) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain_v': int(), 'secret5_plain': int(), 'zk__in4_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out2_cipher_v_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 13) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 13 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 21) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 21 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher_v': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher_v': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in3_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                    'zk__in4_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in5_key_receiver': PublicKeyValue(crypto_backend="elgamal"), 'zk__in6_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(balance[me]) - unhom(total_inheritance_pledged[me]) >= v, all));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher"] = self.state["total_inheritance_pledged", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in2_cipher_v"] = v
                zk__priv["secret4_plain_v"], _ = self.api.dec(zk__data["zk__in2_cipher_v"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in3_key_sender"] = PublicKeyValue([zk__data["zk__in2_cipher_v"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(uint32(zk__priv["secret0_plain"] - zk__priv["secret2_plain"])) >= self.api.range_checked(zk__priv["secret4_plain_v"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(balance[me] - total_inheritance_pledged[me] >= v, all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - v);
                # {
                zk__data["zk__in4_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret5_plain"], zk__priv["zk__in4_cipher_R"] = self.api.dec(zk__data["zk__in4_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret5_plain"] - zk__priv["secret4_plain_v"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # balance[receiver] = balance[receiver] + reveal(v, receiver);
                # {
                zk__data["zk__in5_key_receiver"] = self.api.get_keystore("elgamal").getPk(receiver)
                zk__data["zk__in6_cipher"] = self.state["balance", receiver]
                zk__data["zk__out2_cipher_v"], zk__priv["zk__out2_cipher_v_R"] = self.api.enc(zk__priv["secret4_plain_v"], receiver, crypto_backend="elgamal")

                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', receiver, zk__data["zk__in6_cipher"], zk__data["zk__out2_cipher_v"])

                self.state["balance", receiver] = zk__data["zk__out3_cipher"]
                # }

                self.keep_alive()

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 10] = zk__data["zk__in2_cipher_v"][0:2]
                zk__in[zk__in_start_idx + 10:zk__in_start_idx + 11] = zk__data["zk__in3_key_sender"][0:1]
                zk__in[zk__in_start_idx + 11:zk__in_start_idx + 15] = zk__data["zk__in4_cipher"][0:4]
                zk__in[zk__in_start_idx + 15:zk__in_start_idx + 17] = zk__data["zk__in5_key_receiver"][0:2]
                zk__in[zk__in_start_idx + 17:zk__in_start_idx + 21] = zk__data["zk__in6_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 13] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 32, 0, 0, 0])
    _zk__transfer._can_be_external = False

    def pledge_inheritance(self, recipient: str, amount: int):
        with self._function_ctx(11, name='pledge_inheritance') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'amount': int(),
                }

                recipient = AddressValue(recipient)

                # Encrypt parameters
                zk__priv["amount"] = amount
                amount = CipherValue(self.api.enc(zk__priv["amount"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [recipient, amount]
                zk__out: List[int] = [0 for _ in range(7)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 7):
                        raise RequireException("require(zk__out.length == 7) failed")
                    zk__in: List[int] = [0 for _ in range(24)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[2:3] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[3:5] = amount[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("amount", CipherValue([amount[0], amount[1], zk__in[2]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__pledge_inheritance, recipient, self.locals["amount"], zk__in, 5, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32])

                #Generate proof
                proof = self.api.gen_proof('pledge_inheritance', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('pledge_inheritance', actual_params, [False, True, False, False])
    pledge_inheritance._can_be_external = True

    def _zk__pledge_inheritance(self, recipient: AddressValue, amount: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(9) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain_old_amount': int(), 'secret5_plain_amount': int(), 'secret6_plain': int(), 'zk__in7_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 7) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 7 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 19) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 19 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher_amount': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher_old_amount': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in3_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in4_cipher_amount': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in5_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in6_key_recipient': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in7_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # uint32@me old_amount = inheritance_pledged_send[me][recipient];
                # {
                self.locals.decl("old_amount", self.state["inheritance_pledged_send", msg.sender, recipient])
                # }

                # require(reveal(unhom(balance[me]) - unhom(total_inheritance_pledged[me]) + old_amount >= amount, all));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher"] = self.state["total_inheritance_pledged", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in2_cipher_old_amount"] = self.locals["old_amount"]
                zk__priv["secret4_plain_old_amount"], _ = self.api.dec(zk__data["zk__in2_cipher_old_amount"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in3_key_sender"] = PublicKeyValue([zk__data["zk__in2_cipher_old_amount"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in4_cipher_amount"] = amount
                zk__priv["secret5_plain_amount"], _ = self.api.dec(zk__data["zk__in4_cipher_amount"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in5_key_sender"] = PublicKeyValue([zk__data["zk__in4_cipher_amount"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(uint32(uint32(zk__priv["secret0_plain"] - zk__priv["secret2_plain"]) + zk__priv["secret4_plain_old_amount"])) >= self.api.range_checked(zk__priv["secret5_plain_amount"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(balance[me] - total_inheritance_pledged[me] + old_amount >= amount, all)) failed")
                # }

                self.state["inheritance_pledged_send", msg.sender, recipient] = amount
                # inheritance_pledged_recv[me][recipient] = reveal(amount, recipient);
                # {
                zk__data["zk__in6_key_recipient"] = self.api.get_keystore("ecdh-chaskey").getPk(recipient)
                zk__data["zk__out1_cipher_amount"] = CipherValue(self.api.enc(zk__priv["secret5_plain_amount"], recipient, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["inheritance_pledged_recv", msg.sender, recipient] = zk__data["zk__out1_cipher_amount"]
                # }

                # total_inheritance_pledged[me] = addhom(unhom(total_inheritance_pledged[me]) + amount - old_amount);
                # {
                zk__data["zk__in7_cipher"] = self.state["total_inheritance_pledged", msg.sender]
                zk__priv["secret6_plain"], zk__priv["zk__in7_cipher_R"] = self.api.dec(zk__data["zk__in7_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(zk__priv["secret6_plain"] + uint32(zk__priv["secret5_plain_amount"] - zk__priv["secret4_plain_old_amount"])), msg.sender, crypto_backend="elgamal")

                self.state["total_inheritance_pledged", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                self.keep_alive()

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 10] = zk__data["zk__in2_cipher_old_amount"][0:2]
                zk__in[zk__in_start_idx + 10:zk__in_start_idx + 11] = zk__data["zk__in3_key_sender"][0:1]
                zk__in[zk__in_start_idx + 11:zk__in_start_idx + 13] = zk__data["zk__in4_cipher_amount"][0:2]
                zk__in[zk__in_start_idx + 13:zk__in_start_idx + 14] = zk__data["zk__in5_key_sender"][0:1]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 15] = zk__data["zk__in6_key_recipient"][0:1]
                zk__in[zk__in_start_idx + 15:zk__in_start_idx + 19] = zk__data["zk__in7_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 7] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 32, 32, 0, 0])
    _zk__pledge_inheritance._can_be_external = False

    def claim_inheritance(self, sender: str):
        with self._function_ctx(7, name='claim_inheritance') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                sender = AddressValue(sender)

                actual_params = [sender]
                zk__out: List[int] = [0 for _ in range(24)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 24):
                        raise RequireException("require(zk__out.length == 24) failed")
                    zk__in: List[int] = [0 for _ in range(23)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[2:3] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Call internal function
                    self.api.call_fct(1, self._zk__claim_inheritance, sender, zk__in, 3, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0])

                #Generate proof
                proof = self.api.gen_proof('claim_inheritance', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('claim_inheritance', actual_params, [False, False, False])
    claim_inheritance._can_be_external = True

    def _zk__claim_inheritance(self, sender: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_amount': int(), 'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_amount_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out3_cipher_amount_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 24) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 24 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 20) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 20 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out1_cipher_amount': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher_amount': CipherValue(crypto_backend="elgamal"),
                    'zk__out4_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out5_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out6_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in1_cipher_amount': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in2_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in3_key_sender': PublicKeyValue(crypto_backend="elgamal"), 'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in5_key_sender': PublicKeyValue(crypto_backend="elgamal"), 'zk__in6_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in7_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                if not (uint256(self.state["_now"] - self.state["last_seen", sender]) >= self.state["timeUntilAssumedDead"]):
                    raise RequireException("require(_now - last_seen[sender] >= timeUntilAssumedDead) failed")
                # uint32@me amount = inheritance_pledged_recv[sender][me];
                # {
                self.locals.decl("amount", self.state["inheritance_pledged_recv", sender, msg.sender])
                # }

                # balance[me] = addhom(unhom(balance[me]) + amount);
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher_amount"] = self.locals["amount"]
                zk__priv["secret2_plain_amount"], _ = self.api.dec(zk__data["zk__in1_cipher_amount"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in2_key_sender"] = PublicKeyValue([zk__data["zk__in1_cipher_amount"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(uint32(zk__priv["secret0_plain"] + zk__priv["secret2_plain_amount"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out0_cipher"]
                # }

                # balance[sender] = balance[sender] - reveal(amount, sender);
                # {
                zk__data["zk__in3_key_sender"] = self.api.get_keystore("elgamal").getPk(sender)
                zk__data["zk__in4_cipher"] = self.state["balance", sender]
                zk__data["zk__out1_cipher_amount"], zk__priv["zk__out1_cipher_amount_R"] = self.api.enc(zk__priv["secret2_plain_amount"], sender, crypto_backend="elgamal")

                zk__data["zk__out2_cipher"] = self.api.do_homomorphic_op('-', 'elgamal', sender, zk__data["zk__in4_cipher"], zk__data["zk__out1_cipher_amount"])

                self.state["balance", sender] = zk__data["zk__out2_cipher"]
                # }

                # total_inheritance_pledged[sender] = total_inheritance_pledged[sender] - reveal(amount, sender);
                # {
                zk__data["zk__in5_key_sender"] = self.api.get_keystore("elgamal").getPk(sender)
                zk__data["zk__in6_cipher"] = self.state["total_inheritance_pledged", sender]
                zk__data["zk__out3_cipher_amount"], zk__priv["zk__out3_cipher_amount_R"] = self.api.enc(zk__priv["secret2_plain_amount"], sender, crypto_backend="elgamal")

                zk__data["zk__out4_cipher"] = self.api.do_homomorphic_op('-', 'elgamal', sender, zk__data["zk__in6_cipher"], zk__data["zk__out3_cipher_amount"])

                self.state["total_inheritance_pledged", sender] = zk__data["zk__out4_cipher"]
                # }

                # inheritance_pledged_recv[sender][me] = reveal(0, me);
                # {
                zk__data["zk__out5_cipher"] = CipherValue(self.api.enc(uint32(0), msg.sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["inheritance_pledged_recv", sender, msg.sender] = zk__data["zk__out5_cipher"]
                # }

                # inheritance_pledged_send[sender][me] = reveal(0, sender);
                # {
                zk__data["zk__in7_key_sender"] = self.api.get_keystore("ecdh-chaskey").getPk(sender)
                zk__data["zk__out6_cipher"] = CipherValue(self.api.enc(uint32(0), sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["inheritance_pledged_send", sender, msg.sender] = zk__data["zk__out6_cipher"]
                # }

                self.keep_alive()

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 6] = zk__data["zk__in1_cipher_amount"][0:2]
                zk__in[zk__in_start_idx + 6:zk__in_start_idx + 7] = zk__data["zk__in2_key_sender"][0:1]
                zk__in[zk__in_start_idx + 7:zk__in_start_idx + 9] = zk__data["zk__in3_key_sender"][0:2]
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 13] = zk__data["zk__in4_cipher"][0:4]
                zk__in[zk__in_start_idx + 13:zk__in_start_idx + 15] = zk__data["zk__in5_key_sender"][0:2]
                zk__in[zk__in_start_idx + 15:zk__in_start_idx + 19] = zk__data["zk__in6_cipher"][0:4]
                zk__in[zk__in_start_idx + 19:zk__in_start_idx + 20] = zk__data["zk__in7_key_sender"][0:1]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 24] = self.api.serialize_circuit_outputs(zk__data, [0, 0, 0, 0, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0, 0])
    _zk__claim_inheritance._can_be_external = False


def deploy(*, user: Union[None, bytes, str] = None) -> Inheritance:
    user = me if user is None else user
    return Inheritance.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> Inheritance:
    user = me if user is None else user
    return Inheritance.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], Inheritance, 'Inheritance')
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
