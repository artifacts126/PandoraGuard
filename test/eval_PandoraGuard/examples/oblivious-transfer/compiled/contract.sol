pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_ObliviousTransfer_prepare.sol";
import "./zk__Verify_ObliviousTransfer_send.sol";

contract ObliviousTransfer {
    struct zk__data_prepare {
        uint[4]/*uint32@me<+>*/  zk__in0_cipher_s1;
        uint[4]/*uint32@me<+>*/  zk__in1_cipher_s2;
        bool  zk__out0_plain;
    }

    struct zk__data_send {
        uint[4]/*uint32@receiver<+>*/  zk__out0_cipher;
        uint[4]/*uint32@receiver<+>*/  zk__in0_cipher_b1;
        uint[4]/*uint32@me<+>*/  zk__in1_cipher_x1;
        uint[4]/*uint32@receiver<+>*/  zk__in2_cipher_b2;
        uint[4]/*uint32@me<+>*/  zk__in3_cipher_x2;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_ObliviousTransfer_prepare public constant zk__Verify_ObliviousTransfer_prepare_inst = zk__Verify_ObliviousTransfer_prepare(address(0));
    zk__Verify_ObliviousTransfer_send public constant zk__Verify_ObliviousTransfer_send_inst = zk__Verify_ObliviousTransfer_send(address(0));

    // User state variables
    address public receiver;
    uint[4]/*uint32@receiver<+>*/ public b1;
    uint[4]/*uint32@receiver<+>*/ public b2;
    mapping(uint => uint[4]/*uint32@receiver<+>*/) public result;

    constructor() public {
        receiver = msg.sender;
    }

    function prepare(uint[4]/*uint32@me<+>*/ calldata s1, uint[4]/*uint32@me<+>*/ calldata s2, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 1);
        uint[] memory zk__in = new uint[](18);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[2 + zk__i] = s1[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[6 + zk__i] = s2[zk__i];
            }
        // }

        // Call internal function
        _zk__prepare(s1, s2, zk__in, 10, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_ObliviousTransfer_prepare_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__prepare(uint[4]/*uint32@me<+>*/ memory s1, uint[4]/*uint32@me<+>*/ memory s2, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 1 <= zk__out.length);
        require(zk__in_start_idx + 8 <= zk__in.length);
        zk__data_prepare memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
        // }

        require(msg.sender == receiver);
        // require(reveal((unhom(s1) == reveal(1, me) && unhom(s2) == reveal(0, me)) || (unhom(s1) == reveal(0, me) && unhom(s2) == reveal(1, me)), all));
        // {
            zk__data.zk__in0_cipher_s1 = s1;
            zk__data.zk__in1_cipher_s2 = s2;
            require(zk__data.zk__out0_plain);
        // }

        b1 = s1;
        b2 = s2;

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_s1[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_s2[zk__i];
            }
        // }
    }

    function send(uint32 index, uint[4]/*uint32@me<+>*/ calldata x1, uint[4]/*uint32@me<+>*/ calldata x2, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 4);
        uint[] memory zk__in = new uint[](28);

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
                zk__in[4 + zk__i] = x1[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[8 + zk__i] = x2[zk__i];
            }
        // }

        // Call internal function
        _zk__send(index, x1, x2, zk__in, 12, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_ObliviousTransfer_send_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__send(uint32 index, uint[4]/*uint32@me<+>*/ memory x1, uint[4]/*uint32@me<+>*/ memory x2, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 4 <= zk__out.length);
        require(zk__in_start_idx + 16 <= zk__in.length);
        zk__data_send memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
        // }

        require(msg.sender != receiver);
        require(index >= 0 && index <= 4);
        // result[index] = b1 * reveal(x1, receiver) + b2 * reveal(x2, receiver);
        // {
            zk__data.zk__in0_cipher_b1 = b1;
            zk__data.zk__in1_cipher_x1 = x1;
            zk__data.zk__in2_cipher_b2 = b2;
            zk__data.zk__in3_cipher_x2 = x2;
            result[index] = zk__data.zk__out0_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_b1[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_x1[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher_b2[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 12 + zk__i] = zk__data.zk__in3_cipher_x2[zk__i];
            }
        // }
    }
}