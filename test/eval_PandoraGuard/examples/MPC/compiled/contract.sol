pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_MPC_set_entry.sol";
import "./zk__Verify_MPC_compute.sol";

contract MPC {
    struct zk__data_compute {
        uint[4]/*uint32@receiver<+>*/  zk__out0_cipher;
        uint[4]/*uint32@receiver<+>*/  zk__in0_cipher_vec;
        uint[4]/*uint32@receiver<+>*/  zk__in1_cipher_offset;
        uint[4]/*uint32@me<+>*/  zk__in3_cipher_x;
        uint32  zk__in2_plain_index;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_MPC_set_entry public constant zk__Verify_MPC_set_entry_inst = zk__Verify_MPC_set_entry(address(0));
    zk__Verify_MPC_compute public constant zk__Verify_MPC_compute_inst = zk__Verify_MPC_compute(address(0));

    // User state variables
    address public receiver;
    uint[4]/*uint32@receiver<+>*/ public vec;
    uint[4]/*uint32@receiver<+>*/ public offset;
    mapping(uint => uint[4]/*uint32@receiver<+>*/) public result;

    constructor() public {
        receiver = msg.sender;
    }

    function set_entry(uint[4]/*uint32@me<+>*/ calldata val, uint[4]/*uint32@me<+>*/ calldata os, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 0);
        uint[] memory zk__in = new uint[](10);

        // Request static public keys
        // {
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[2 + zk__i] = val[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[6 + zk__i] = os[zk__i];
            }
        // }

        // Call internal function
        _zk__set_entry(val, os);

        // Verify zk proof of execution
        zk__Verify_MPC_set_entry_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__set_entry(uint[4]/*uint32@me<+>*/ memory val, uint[4]/*uint32@me<+>*/ memory os) internal {
        require(msg.sender == receiver);
        vec = val;
        offset = os;
    }

    function compute(uint32 index, uint[4]/*uint32@me<+>*/ calldata x, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 4);
        uint[] memory zk__in = new uint[](21);

        // Request static public keys
        // {
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(receiver);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[2] = _tmp_key_Elgamal[0];
            zk__in[3] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[4 + zk__i] = x[zk__i];
            }
        // }

        // Call internal function
        _zk__compute(index, x, zk__in, 8, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_MPC_compute_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__compute(uint32 index, uint[4]/*uint32@me<+>*/ memory x, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 4 <= zk__out.length);
        require(zk__in_start_idx + 13 <= zk__in.length);
        zk__data_compute memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
        // }

        require(index >= 0 && index <= 9);
        // result[index] = (vec + offset * index) * reveal(x, receiver);
        // {
            zk__data.zk__in0_cipher_vec = vec;
            zk__data.zk__in1_cipher_offset = offset;
            zk__data.zk__in2_plain_index = index;
            zk__data.zk__in3_cipher_x = x;
            result[index] = zk__data.zk__out0_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_vec[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_offset[zk__i];
            }
            zk__in[zk__in_start_idx + 8] = uint(zk__data.zk__in2_plain_index);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 9 + zk__i] = zk__data.zk__in3_cipher_x[zk__i];
            }
        // }
    }
}