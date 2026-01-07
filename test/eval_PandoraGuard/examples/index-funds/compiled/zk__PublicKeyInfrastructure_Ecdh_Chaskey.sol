pragma solidity ^0.8.2;

contract zk__PublicKeyInfrastructure_Ecdh_Chaskey {
    mapping(address => uint[1]) pks;
    mapping(address => bool) hasAnnounced;

    function announcePk(uint[1] calldata pk) external {
        bool all_zero = true;
        for (uint i = 0; i < 1; ++i) {
            all_zero = all_zero && (pk[i] == 0);
        }
        require(!all_zero, "ERROR: 0 is not a valid public key.");
        pks[msg.sender] = pk;
        hasAnnounced[msg.sender] = true;
    }

    function getPk(address a) public view returns(uint[1] memory) {
        require(hasAnnounced[a]);
        return pks[a];
    }
}
