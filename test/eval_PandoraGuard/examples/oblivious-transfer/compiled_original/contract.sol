pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract ObliviousTransfer is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    address public receiver;
    uint32 public b1;
    uint32 public b2;
    mapping(uint => uint32) public result;

    function prepare(uint32 s1, uint32 s2) public {
        require(msg.sender == receiver);
        require((s1 == 1 && s2 == 0) || (s1 == 0 && s2 == 1));
        b1 = s1;
        b2 = s2;
    }

    function send(uint32 index, uint32 x1, uint32 x2) public {
        require(msg.sender != receiver);
        require(index >= 0 && index <= 4);
        result[index] = b1 * x1 + b2 * x2;
    }

    function initialize() public initializer {
        receiver = msg.sender;
    }
}