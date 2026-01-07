pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract Inheritance is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    uint public DAY;
    uint public timeUntilAssumedDead;
    mapping(address => uint32) public balance;
    mapping(address => uint32) public total_inheritance_pledged;
    mapping(address => mapping(address => uint32)) public inheritance_pledged_recv;
    mapping(address => mapping(address => uint32)) public inheritance_pledged_send;
    mapping(address => uint) public last_seen;
    uint public _now;

    function buy() public payable {
        balance[msg.sender] = balance[msg.sender] + uint32(msg.value);
        keep_alive();
    }

    function sell(uint32 v) public {
        require(balance[msg.sender] - total_inheritance_pledged[msg.sender] >= v);
        balance[msg.sender] = balance[msg.sender] - v;
        payable(msg.sender).transfer(v);
        keep_alive();
    }

    function transfer(uint32 v, address receiver) public {
        require(balance[msg.sender] - total_inheritance_pledged[msg.sender] >= v);
        balance[msg.sender] = balance[msg.sender] - v;
        balance[receiver] = balance[receiver] + v;
        keep_alive();
    }

    function pledge_inheritance(address recipient, uint32 amount) public {
        uint32 old_amount = inheritance_pledged_send[msg.sender][recipient];
        require(balance[msg.sender] - total_inheritance_pledged[msg.sender] + old_amount >= amount);
        inheritance_pledged_send[msg.sender][recipient] = amount;
        inheritance_pledged_recv[msg.sender][recipient] = amount;
        total_inheritance_pledged[msg.sender] = total_inheritance_pledged[msg.sender] + amount - old_amount;
        keep_alive();
    }

    function claim_inheritance(address sender) public {
        require(_now - last_seen[sender] >= timeUntilAssumedDead);
        uint32 amount = inheritance_pledged_recv[sender][msg.sender];
        balance[msg.sender] = balance[msg.sender] + amount;
        balance[sender] = balance[sender] - amount;
        total_inheritance_pledged[sender] = total_inheritance_pledged[sender] - amount;
        inheritance_pledged_recv[sender][msg.sender] = 0;
        inheritance_pledged_send[sender][msg.sender] = 0;
        keep_alive();
    }

    function keep_alive() public {
        last_seen[msg.sender] = _now;
    }

    function _test_advance_time() public {
        _now = _now + timeUntilAssumedDead;
    }

    function initialize() public initializer {
        DAY = 24 * 60 * 60;
        timeUntilAssumedDead = 120 * DAY;
        _now = block.timestamp;
    }
}