pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_Token_buy.sol";
import "./zk__Verify_Token_transfer.sol";
import "./zk__Verify_Token_sell.sol";

contract Token {
    struct zk__data_buy {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint32  zk__in1_plain;
    }

    struct zk__data_transfer {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher_value;
        uint[4]/*uint32@x<+>*/  zk__out3_cipher;
        uint[4]/*uint32@me<+>*/  zk__in0_cipher_value;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[2]  zk__in3_key_to;
        bool  zk__out0_plain;
    }

    struct zk__data_sell {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__in0_cipher_amount;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint32  zk__out2_plain_amount;
        bool  zk__out0_plain;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_Token_buy public constant zk__Verify_Token_buy_inst = zk__Verify_Token_buy(address(0));
    zk__Verify_Token_transfer public constant zk__Verify_Token_transfer_inst = zk__Verify_Token_transfer(address(0));
    zk__Verify_Token_sell public constant zk__Verify_Token_sell_inst = zk__Verify_Token_sell(address(0));

    // User state variables
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public balance;

    constructor() public {

    }

    function buy(uint[] calldata zk__out, uint[8] calldata zk__proof) external payable {
        require(zk__out.length == 4);
        uint[] memory zk__in = new uint[](7);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__buy(zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Token_buy_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__buy(uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 4 <= zk__out.length);
        require(zk__in_start_idx + 5 <= zk__in.length);
        zk__data_buy memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
        // }

        require(msg.value <= 100000);
        // balance[me] = addhom(unhom(balance[me]) + reveal(uint32(msg.value), me));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_plain = uint32(msg.value);
            balance[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = uint(zk__data.zk__in1_plain);
        // }
    }

    function transfer(uint[4]/*uint32@me<+>*/ calldata value, address to, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 13);
        uint[] memory zk__in = new uint[](24);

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
                zk__in[2 + zk__i] = value[zk__i];
            }
        // }

        // Call internal function
        _zk__transfer(value, to, zk__in, 6, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Token_transfer_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__transfer(uint[4]/*uint32@me<+>*/ memory value, address to, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 13 <= zk__out.length);
        require(zk__in_start_idx + 18 <= zk__in.length);
        zk__data_transfer memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher_value[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
        // }

        // require(reveal(unhom(value) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_cipher_value = value;
            zk__data.zk__in1_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - unhom(value));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[to] = balance[to] + reveal(value, to);
        // {
            zk__data.zk__in3_key_to = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(to);
            zk__data.zk__in4_cipher = balance[to];
            balance[to] = zk__data.zk__out3_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_value[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in3_key_to[0];
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in3_key_to[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 14 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
        // }
    }

    function sell(uint[4]/*uint32@me<+>*/ calldata amount, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 6);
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
                zk__in[2 + zk__i] = amount[zk__i];
            }
        // }

        // Call internal function
        _zk__sell(amount, zk__in, 6, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Token_sell_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__sell(uint[4]/*uint32@me<+>*/ memory amount, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 6 <= zk__out.length);
        require(zk__in_start_idx + 12 <= zk__in.length);
        zk__data_sell memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            zk__data.zk__out2_plain_amount = uint32(zk__out[zk__out_start_idx + 5]);
        // }

        // require(reveal(unhom(amount) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_cipher_amount = amount;
            zk__data.zk__in1_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - unhom(amount));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // payable(msg.sender).transfer(reveal(amount, all));
        // {
            payable(msg.sender).transfer(zk__data.zk__out2_plain_amount);
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_amount[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
        // }
    }
}