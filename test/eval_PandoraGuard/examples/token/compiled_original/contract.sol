pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract Token is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    mapping(address => uint32) public balance;

    function buy() public payable {
        require(msg.value <= 100000);
        balance[msg.sender] = balance[msg.sender] + uint32(msg.value);
    }

    function transfer(uint32 value, address to) public {
        require(value <= balance[msg.sender]);
        balance[msg.sender] = balance[msg.sender] - value;
        balance[to] = balance[to] + value;
    }

    function sell(uint32 amount) public {
        require(amount <= balance[msg.sender]);
        balance[msg.sender] = balance[msg.sender] - amount;
        payable(msg.sender).transfer(amount);
    }

    function initialize() public initializer {

    }
}