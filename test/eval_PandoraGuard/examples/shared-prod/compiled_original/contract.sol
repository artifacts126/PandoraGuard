pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract SharedProd is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    address public owner;
    uint32 public secret;
    mapping(address => uint32) public secret_result;

    function set_secret(uint32 x) public {
        require(msg.sender == owner);
        secret = x;
    }

    function foo(uint32 x) public {
        secret_result[msg.sender] = secret * x;
    }

    function initialize() public initializer {
        owner = msg.sender;
    }
}