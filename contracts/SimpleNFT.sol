// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

/**
 * @title SimpleNFT
 * @dev A simple NFT contract for testing purposes
 */
contract SimpleNFT {
    string public name;
    string public symbol;
    uint256 public totalSupply;
    uint256 public nextTokenId;
    
    mapping(uint256 => address) public ownerOf;
    mapping(address => uint256) public balanceOf;
    mapping(uint256 => string) public tokenURI;
    
    address public owner;
    
    event Transfer(address indexed from, address indexed to, uint256 indexed tokenId);
    event NFTMinted(address indexed to, uint256 indexed tokenId, string tokenURI);
    
    modifier onlyOwner() {
        require(msg.sender == owner, "Not the owner");
        _;
    }
    
    constructor(string memory _name, string memory _symbol) {
        name = _name;
        symbol = _symbol;
        owner = msg.sender;
        nextTokenId = 1;
    }
    
    function mint(address to, string memory _tokenURI) public onlyOwner {
        require(to != address(0), "Mint to zero address");
        
        uint256 tokenId = nextTokenId++;
        ownerOf[tokenId] = to;
        balanceOf[to]++;
        tokenURI[tokenId] = _tokenURI;
        totalSupply++;
        
        emit Transfer(address(0), to, tokenId);
        emit NFTMinted(to, tokenId, _tokenURI);
    }
    
    function transfer(address to, uint256 tokenId) public {
        require(ownerOf[tokenId] == msg.sender, "Not the owner");
        require(to != address(0), "Transfer to zero address");
        
        ownerOf[tokenId] = to;
        balanceOf[msg.sender]--;
        balanceOf[to]++;
        
        emit Transfer(msg.sender, to, tokenId);
    }
    
    function getTokenURI(uint256 tokenId) public view returns (string memory) {
        require(ownerOf[tokenId] != address(0), "Token does not exist");
        return tokenURI[tokenId];
    }
    
    function getOwnerOf(uint256 tokenId) public view returns (address) {
        return ownerOf[tokenId];
    }
    
    function getBalance(address account) public view returns (uint256) {
        return balanceOf[account];
    }
}




