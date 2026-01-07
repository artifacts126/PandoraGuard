pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract MPC is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    address public receiver;
    uint32 public vec;
    uint32 public offset;
    mapping(uint => uint32) public result;

    function set_entry(uint32 val, uint32 os) public {
        require(msg.sender == receiver);
        vec = val;
        offset = os;
    }

    function compute(uint32 index, uint32 x) public {
        require(index >= 0 && index <= 9);
        result[index] = (vec + offset * index) * x;
    }

    function initialize() public initializer {
        receiver = msg.sender;
    }
}