pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_SharedProd_set_secret.sol";
import "./zk__Verify_SharedProd_foo.sol";
import "./zk__Verify_SharedProd_show_result.sol";

contract SharedProd {
    struct zk__data_foo {
        uint[4]/*uint32@owner<+>*/  zk__out0_cipher;
        uint[4]/*uint32@owner<+>*/  zk__in0_cipher_secret;
        uint[4]/*uint32@me<+>*/  zk__in1_cipher_x;
    }

    struct zk__data_show_result {
        uint[4]/*uint32@owner<+>*/  zk__in0_cipher;
        uint32  zk__out0_plain;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_SharedProd_set_secret public constant zk__Verify_SharedProd_set_secret_inst = zk__Verify_SharedProd_set_secret(address(0));
    zk__Verify_SharedProd_foo public constant zk__Verify_SharedProd_foo_inst = zk__Verify_SharedProd_foo(address(0));
    zk__Verify_SharedProd_show_result public constant zk__Verify_SharedProd_show_result_inst = zk__Verify_SharedProd_show_result(address(0));

    // User state variables
    address public owner;
    uint[4]/*uint32@owner<+>*/ public secret;
    mapping(address => uint[4]/*uint32@owner<+>*/) public secret_result;
    mapping(address => uint32) public public_result;

    constructor() public {
        owner = msg.sender;
    }

    function set_secret(uint[4]/*uint32@me<+>*/ calldata x, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 0);
        uint[] memory zk__in = new uint[](6);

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
                zk__in[2 + zk__i] = x[zk__i];
            }
        // }

        // Call internal function
        _zk__set_secret(x);

        // Verify zk proof of execution
        zk__Verify_SharedProd_set_secret_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__set_secret(uint[4]/*uint32@me<+>*/ memory x) internal {
        require(msg.sender == owner);
        secret = x;
    }

    function foo(uint[4]/*uint32@me<+>*/ calldata x, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 4);
        uint[] memory zk__in = new uint[](16);

        // Request static public keys
        // {
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(owner);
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
        _zk__foo(x, zk__in, 8, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_SharedProd_foo_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__foo(uint[4]/*uint32@me<+>*/ memory x, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 4 <= zk__out.length);
        require(zk__in_start_idx + 8 <= zk__in.length);
        zk__data_foo memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
        // }

        // secret_result[me] = secret * reveal(x, owner);
        // {
            zk__data.zk__in0_cipher_secret = secret;
            zk__data.zk__in1_cipher_x = x;
            secret_result[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_secret[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_x[zk__i];
            }
        // }
    }

    function show_result(address target, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 1);
        uint[] memory zk__in = new uint[](6);

        // Request static public keys
        // {
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__show_result(target, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_SharedProd_show_result_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__show_result(address target, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 1 <= zk__out.length);
        require(zk__in_start_idx + 4 <= zk__in.length);
        zk__data_show_result memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = uint32(zk__out[zk__out_start_idx + 0]);
        // }

        require(msg.sender == owner);
        // public_result[target] = reveal(secret_result[target], all);
        // {
            zk__data.zk__in0_cipher = secret_result[target];
            public_result[target] = zk__data.zk__out0_plain;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
        // }
    }
}