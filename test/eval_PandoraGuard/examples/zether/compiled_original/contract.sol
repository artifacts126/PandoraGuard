pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract Zether is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    uint public EPOCH_SIZE;
    mapping(address => uint) public lastrollover;
    mapping(address => uint32) public balance;
    mapping(address => uint32) public pending;
    mapping(address => uint128) public vault;

    function fund() public payable {
        rollover(msg.sender);
        balance[msg.sender] = balance[msg.sender] + uint32(msg.value);
    }

    function transfer(address to, uint32 val) public {
        rollover(msg.sender);
        rollover(to);
        require(val <= balance[msg.sender]);
        balance[msg.sender] = balance[msg.sender] - val;
        pending[to] = pending[to] + val;
    }

    function burn(uint32 val) public {
        rollover(msg.sender);
        require(val <= balance[msg.sender]);
        balance[msg.sender] = balance[msg.sender] - val;
        payable(msg.sender).transfer(val);
    }

    function into_vault(uint32 val) public {
        rollover(msg.sender);
        require(val <= balance[msg.sender]);
        vault[msg.sender] = vault[msg.sender] + val;
        balance[msg.sender] = balance[msg.sender] - val;
    }

    function from_vault(uint32 val) public {
        require(val <= vault[msg.sender]);
        vault[msg.sender] = vault[msg.sender] - val;
        balance[msg.sender] = balance[msg.sender] + val;
    }

    function rollover(address y) internal {
        uint e = block.number / EPOCH_SIZE;
        if (lastrollover[y] < e) {
            balance[y] = balance[y] + pending[y];
            pending[y] = 0;
            lastrollover[y] = e;
        }
    }

    function initialize() public initializer {
        EPOCH_SIZE = 1;
    }
}