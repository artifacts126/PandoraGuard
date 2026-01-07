pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_Zether_fund.sol";
import "./zk__Verify_Zether_transfer.sol";
import "./zk__Verify_Zether_burn.sol";
import "./zk__Verify_Zether_into_vault.sol";
import "./zk__Verify_Zether_from_vault.sol";

contract Zether {
    struct zk__data_fund {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint32  zk__in1_plain;
    }

    struct zk__data_transfer {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher_val;
        uint[4]/*uint32@x<+>*/  zk__out3_cipher;
        uint[4]/*uint32@me<+>*/  zk__in0_cipher_val;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[2]  zk__in3_key_to;
        bool  zk__out0_plain;
    }

    struct zk__data_burn {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint32  zk__in0_plain_val;
        bool  zk__out0_plain;
    }

    struct zk__data_into_vault {
        uint[4]/*uint32@me<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in5_cipher;
        uint[3]/*uint128@me*/  zk__out1_cipher;
        uint[3]/*uint32@me*/  zk__in0_cipher_val;
        uint[3]/*uint128@x*/  zk__in3_cipher;
        uint[1]  zk__in1_key_sender;
        uint[1]  zk__in4_key_sender;
        bool  zk__out0_plain;
    }

    struct zk__data_from_vault {
        uint[4]/*uint32@me<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in6_cipher;
        uint[3]/*uint128@me*/  zk__out1_cipher;
        uint[3]/*uint32@me*/  zk__in0_cipher_val;
        uint[3]/*uint128@x*/  zk__in2_cipher;
        uint[3]/*uint128@x*/  zk__in4_cipher;
        uint[1]  zk__in1_key_sender;
        uint[1]  zk__in3_key_sender;
        uint[1]  zk__in5_key_sender;
        bool  zk__out0_plain;
    }

    struct zk__data_rollover {
        uint[4]/*uint32@x<+>*/  zk__out0_cipher;
        uint[4]/*uint32@all<+>*/  zk__out1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in3_cipher;
        uint[2]  zk__in1_key_y;
        uint[2]  zk__in4_key_y;
        bool  zk__in0_plain;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_Zether_fund public constant zk__Verify_Zether_fund_inst = zk__Verify_Zether_fund(address(0));
    zk__Verify_Zether_transfer public constant zk__Verify_Zether_transfer_inst = zk__Verify_Zether_transfer(address(0));
    zk__Verify_Zether_burn public constant zk__Verify_Zether_burn_inst = zk__Verify_Zether_burn(address(0));
    zk__Verify_Zether_into_vault public constant zk__Verify_Zether_into_vault_inst = zk__Verify_Zether_into_vault(address(0));
    zk__Verify_Zether_from_vault public constant zk__Verify_Zether_from_vault_inst = zk__Verify_Zether_from_vault(address(0));

    // User state variables
    uint public EPOCH_SIZE = 1;
    mapping(address => uint) public lastrollover;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public balance;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public pending;
    mapping(address/*!x*/ => uint[3]/*uint128@x*/) public vault;

    constructor() public {

    }

    function rollover(address y, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 8 <= zk__out.length);
        require(zk__in_start_idx + 13 <= zk__in.length);
        zk__data_rollover memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 4 + zk__i];
            }
        // }

        uint e = block.number / EPOCH_SIZE;
        /* if (lastrollover[y] < e) {
            balance[y] = balance[y] + pending[y];
            pending[y] = reveal(0, y);
            lastrollover[y] = e;
        } */
        // {
            zk__data.zk__in0_plain = lastrollover[y] < e;
            if (zk__data.zk__in0_plain) {
                // balance[y] = balance[y] + pending[y];
                // {
                    zk__data.zk__in1_key_y = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(y);
                    zk__data.zk__in2_cipher = balance[y];
                    zk__data.zk__in3_cipher = pending[y];
                    balance[y] = zk__data.zk__out0_cipher;
                // }

                // pending[y] = reveal(0, y);
                // {
                    zk__data.zk__in4_key_y = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(y);
                    pending[y] = zk__data.zk__out1_cipher;
                // }

                lastrollover[y] = e;
            }
        // }

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_plain ? 1 : 0;
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in1_key_y[0];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_y[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 3 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 7 + zk__i] = zk__data.zk__in3_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 11] = zk__data.zk__in4_key_y[0];
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in4_key_y[1];
        // }
    }

    function fund(uint[] calldata zk__out, uint[8] calldata zk__proof) external payable {
        require(zk__out.length == 12);
        uint[] memory zk__in = new uint[](20);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__fund(zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Zether_fund_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__fund(uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 12 <= zk__out.length);
        require(zk__in_start_idx + 18 <= zk__in.length);
        zk__data_fund memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
        // }

        rollover(msg.sender, zk__in, zk__in_start_idx + 5, zk__out, zk__out_start_idx + 4);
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

    function transfer(address to, uint[4]/*uint32@me<+>*/ calldata val, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 29);
        uint[] memory zk__in = new uint[](50);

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
                zk__in[2 + zk__i] = val[zk__i];
            }
        // }

        // Call internal function
        _zk__transfer(to, val, zk__in, 6, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Zether_transfer_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__transfer(address to, uint[4]/*uint32@me<+>*/ memory val, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 29 <= zk__out.length);
        require(zk__in_start_idx + 44 <= zk__in.length);
        zk__data_transfer memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher_val[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
        // }

        rollover(msg.sender, zk__in, zk__in_start_idx + 18, zk__out, zk__out_start_idx + 13);
        rollover(to, zk__in, zk__in_start_idx + 31, zk__out, zk__out_start_idx + 21);
        // require(reveal(unhom(val) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_cipher_val = val;
            zk__data.zk__in1_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - unhom(val));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // pending[to] = pending[to] + reveal(val, to);
        // {
            zk__data.zk__in3_key_to = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(to);
            zk__data.zk__in4_cipher = pending[to];
            pending[to] = zk__data.zk__out3_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_val[zk__i];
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

    function burn(uint32 val, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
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

        // Call internal function
        _zk__burn(val, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Zether_burn_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__burn(uint32 val, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 13 <= zk__out.length);
        require(zk__in_start_idx + 22 <= zk__in.length);
        zk__data_burn memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
        // }

        rollover(msg.sender, zk__in, zk__in_start_idx + 9, zk__out, zk__out_start_idx + 5);
        // require(reveal(reveal(val, me) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_plain_val = val;
            zk__data.zk__in1_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - reveal(val, me));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        payable(msg.sender).transfer(val);

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = uint(zk__data.zk__in0_plain_val);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 1 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 5 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
        // }
    }

    function into_vault(uint[3]/*uint32@me*/ calldata val, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 15);
        uint[] memory zk__in = new uint[](32);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Ecdh_Chaskey[0];
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[1] = _tmp_key_Elgamal[0];
            zk__in[2] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            zk__in[3] = val[0];
            zk__in[4] = val[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory val = [val[0], val[1], zk__in[0]];
        // }

        // Call internal function
        _zk__into_vault(val, zk__in, 5, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Zether_into_vault_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__into_vault(uint[3]/*uint32@me*/ memory val, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 15 <= zk__out.length);
        require(zk__in_start_idx + 27 <= zk__in.length);
        zk__data_into_vault memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            zk__data.zk__out1_cipher[0] = zk__out[zk__out_start_idx + 1];
            zk__data.zk__out1_cipher[1] = zk__out[zk__out_start_idx + 2];
            zk__data.zk__out1_cipher[2] = zk__in[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 3 + zk__i];
            }
        // }

        rollover(msg.sender, zk__in, zk__in_start_idx + 14, zk__out, zk__out_start_idx + 7);
        // require(reveal(val <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_cipher_val = val;
            zk__data.zk__in1_key_sender = [zk__data.zk__in0_cipher_val[2]];
            zk__data.zk__in2_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // vault[me] = vault[me] + val;
        // {
            zk__data.zk__in3_cipher = vault[msg.sender];
            zk__data.zk__in4_key_sender = [zk__data.zk__in3_cipher[2]];
            vault[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[me] = addhom(unhom(balance[me]) - val);
        // {
            zk__data.zk__in5_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_cipher_val[0];
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in0_cipher_val[1];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_sender[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 3 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 7] = zk__data.zk__in3_cipher[0];
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in3_cipher[1];
            zk__in[zk__in_start_idx + 9] = zk__data.zk__in4_key_sender[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 10 + zk__i] = zk__data.zk__in5_cipher[zk__i];
            }
        // }
    }

    function from_vault(uint[3]/*uint32@me*/ calldata val, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 7);
        uint[] memory zk__in = new uint[](18);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Ecdh_Chaskey[0];
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[1] = _tmp_key_Elgamal[0];
            zk__in[2] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            zk__in[3] = val[0];
            zk__in[4] = val[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory val = [val[0], val[1], zk__in[0]];
        // }

        // Call internal function
        _zk__from_vault(val, zk__in, 5, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Zether_from_vault_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__from_vault(uint[3]/*uint32@me*/ memory val, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 7 <= zk__out.length);
        require(zk__in_start_idx + 13 <= zk__in.length);
        zk__data_from_vault memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            zk__data.zk__out1_cipher[0] = zk__out[zk__out_start_idx + 1];
            zk__data.zk__out1_cipher[1] = zk__out[zk__out_start_idx + 2];
            zk__data.zk__out1_cipher[2] = zk__in[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 3 + zk__i];
            }
        // }

        // require(reveal(val <= vault[me], all));
        // {
            zk__data.zk__in0_cipher_val = val;
            zk__data.zk__in1_key_sender = [zk__data.zk__in0_cipher_val[2]];
            zk__data.zk__in2_cipher = vault[msg.sender];
            zk__data.zk__in3_key_sender = [zk__data.zk__in2_cipher[2]];
            require(zk__data.zk__out0_plain);
        // }

        // vault[me] = vault[me] - val;
        // {
            zk__data.zk__in4_cipher = vault[msg.sender];
            zk__data.zk__in5_key_sender = [zk__data.zk__in4_cipher[2]];
            vault[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[me] = addhom(unhom(balance[me]) + val);
        // {
            zk__data.zk__in6_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_cipher_val[0];
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in0_cipher_val[1];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_sender[0];
            zk__in[zk__in_start_idx + 3] = zk__data.zk__in2_cipher[0];
            zk__in[zk__in_start_idx + 4] = zk__data.zk__in2_cipher[1];
            zk__in[zk__in_start_idx + 5] = zk__data.zk__in3_key_sender[0];
            zk__in[zk__in_start_idx + 6] = zk__data.zk__in4_cipher[0];
            zk__in[zk__in_start_idx + 7] = zk__data.zk__in4_cipher[1];
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in5_key_sender[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 9 + zk__i] = zk__data.zk__in6_cipher[zk__i];
            }
        // }
    }
}