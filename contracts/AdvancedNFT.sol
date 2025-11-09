// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/token/ERC721/extensions/ERC721Enumerable.sol";
import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "@openzeppelin/contracts/token/ERC721/extensions/ERC721Burnable.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/security/Pausable.sol";
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";
import "@openzeppelin/contracts/utils/Counters.sol";
import "@openzeppelin/contracts/utils/math/SafeMath.sol";

/**
 * @title AdvancedNFT
 * @dev Advanced NFT contract with multiple features including:
 * - Enumerable tokens
 * - URI storage
 * - Burnable NFTs
 * - Pausable transfers
 * - Royalty system
 * - Batch operations
 */
contract AdvancedNFT is 
    ERC721, 
    ERC721Enumerable, 
    ERC721URIStorage, 
    ERC721Burnable, 
    Ownable, 
    Pausable, 
    ReentrancyGuard 
{
    using Counters for Counters.Counter;
    using SafeMath for uint256;
    
    Counters.Counter private _tokenIdCounter;
    
    // NFT configuration
    uint256 public constant MAX_SUPPLY = 10000;
    uint256 public constant MAX_MINT_PER_TX = 10;
    uint256 public mintPrice = 0.01 ether;
    bool public publicMintingEnabled = false;
    
    // Royalty system
    uint256 public royaltyPercentage = 500; // 5% (500 basis points)
    address public royaltyRecipient;
    
    // Metadata
    string private _baseTokenURI;
    string private _contractURI;
    
    // Whitelist for presale
    mapping(address => bool) public whitelisted;
    mapping(address => uint256) public whitelistMintCount;
    uint256 public whitelistMintLimit = 3;
    
    // Events
    event NFTMinted(address indexed to, uint256 indexed tokenId, string tokenURI);
    event BatchMinted(address indexed to, uint256[] tokenIds);
    event MintPriceUpdated(uint256 newPrice);
    event PublicMintingToggled(bool enabled);
    event RoyaltyUpdated(uint256 percentage, address recipient);
    event WhitelistUpdated(address indexed account, bool status);
    
    constructor(
        string memory name,
        string memory symbol,
        string memory baseURI,
        address _royaltyRecipient
    ) ERC721(name, symbol) {
        require(_royaltyRecipient != address(0), "Invalid royalty recipient");
        royaltyRecipient = _royaltyRecipient;
        _baseTokenURI = baseURI;
    }
    
    /**
     * @dev Public minting function
     */
    function mint(uint256 quantity) external payable nonReentrant whenNotPaused {
        require(publicMintingEnabled, "Public minting not enabled");
        require(quantity > 0 && quantity <= MAX_MINT_PER_TX, "Invalid quantity");
        require(totalSupply().add(quantity) <= MAX_SUPPLY, "Exceeds max supply");
        require(msg.value >= mintPrice.mul(quantity), "Insufficient payment");
        
        _mintMultiple(msg.sender, quantity);
    }
    
    /**
     * @dev Whitelist minting function
     */
    function whitelistMint(uint256 quantity) external payable nonReentrant whenNotPaused {
        require(whitelisted[msg.sender], "Not whitelisted");
        require(quantity > 0 && quantity <= MAX_MINT_PER_TX, "Invalid quantity");
        require(whitelistMintCount[msg.sender].add(quantity) <= whitelistMintLimit, "Exceeds whitelist limit");
        require(totalSupply().add(quantity) <= MAX_SUPPLY, "Exceeds max supply");
        require(msg.value >= mintPrice.mul(quantity), "Insufficient payment");
        
        whitelistMintCount[msg.sender] = whitelistMintCount[msg.sender].add(quantity);
        _mintMultiple(msg.sender, quantity);
    }
    
    /**
     * @dev Owner minting function
     */
    function ownerMint(address to, uint256 quantity) external onlyOwner {
        require(totalSupply().add(quantity) <= MAX_SUPPLY, "Exceeds max supply");
        _mintMultiple(to, quantity);
    }
    
    /**
     * @dev Internal function to mint multiple NFTs
     */
    function _mintMultiple(address to, uint256 quantity) internal {
        uint256[] memory tokenIds = new uint256[](quantity);
        
        for (uint256 i = 0; i < quantity; i++) {
            _tokenIdCounter.increment();
            uint256 tokenId = _tokenIdCounter.current();
            _safeMint(to, tokenId);
            tokenIds[i] = tokenId;
        }
        
        emit BatchMinted(to, tokenIds);
    }
    
    /**
     * @dev Set token URI for a specific token
     */
    function setTokenURI(uint256 tokenId, string memory tokenURI) external onlyOwner {
        require(_exists(tokenId), "Token does not exist");
        _setTokenURI(tokenId, tokenURI);
    }
    
    /**
     * @dev Update mint price (only owner)
     */
    function updateMintPrice(uint256 _mintPrice) external onlyOwner {
        mintPrice = _mintPrice;
        emit MintPriceUpdated(_mintPrice);
    }
    
    /**
     * @dev Toggle public minting (only owner)
     */
    function togglePublicMinting() external onlyOwner {
        publicMintingEnabled = !publicMintingEnabled;
        emit PublicMintingToggled(publicMintingEnabled);
    }
    
    /**
     * @dev Update royalty settings (only owner)
     */
    function updateRoyalty(uint256 _percentage, address _recipient) external onlyOwner {
        require(_percentage <= 1000, "Royalty too high"); // Max 10%
        require(_recipient != address(0), "Invalid recipient");
        
        royaltyPercentage = _percentage;
        royaltyRecipient = _recipient;
        
        emit RoyaltyUpdated(_percentage, _recipient);
    }
    
    /**
     * @dev Add/remove from whitelist (only owner)
     */
    function updateWhitelist(address account, bool status) external onlyOwner {
        whitelisted[account] = status;
        emit WhitelistUpdated(account, status);
    }
    
    /**
     * @dev Batch whitelist update
     */
    function batchUpdateWhitelist(address[] calldata accounts, bool[] calldata statuses) external onlyOwner {
        require(accounts.length == statuses.length, "Arrays length mismatch");
        
        for (uint256 i = 0; i < accounts.length; i++) {
            whitelisted[accounts[i]] = statuses[i];
            emit WhitelistUpdated(accounts[i], statuses[i]);
        }
    }
    
    /**
     * @dev Pause all transfers (only owner)
     */
    function pause() external onlyOwner {
        _pause();
    }
    
    /**
     * @dev Unpause all transfers (only owner)
     */
    function unpause() external onlyOwner {
        _unpause();
    }
    
    /**
     * @dev Withdraw contract balance (only owner)
     */
    function withdraw() external onlyOwner nonReentrant {
        uint256 balance = address(this).balance;
        require(balance > 0, "No balance to withdraw");
        
        payable(owner()).transfer(balance);
    }
    
    /**
     * @dev Emergency withdraw specific token (only owner)
     */
    function emergencyWithdraw(address token, uint256 amount) external onlyOwner {
        if (token == address(0)) {
            payable(owner()).transfer(amount);
        } else {
            IERC20(token).transfer(owner(), amount);
        }
    }
    
    // View functions
    function getTokenIdsByOwner(address owner) external view returns (uint256[] memory) {
        uint256 tokenCount = balanceOf(owner);
        uint256[] memory tokenIds = new uint256[](tokenCount);
        
        for (uint256 i = 0; i < tokenCount; i++) {
            tokenIds[i] = tokenOfOwnerByIndex(owner, i);
        }
        
        return tokenIds;
    }
    
    function getContractURI() external view returns (string memory) {
        return _contractURI;
    }
    
    function setContractURI(string memory contractURI) external onlyOwner {
        _contractURI = contractURI;
    }
    
    // Required overrides for multiple inheritance
    function _beforeTokenTransfer(
        address from,
        address to,
        uint256 tokenId,
        uint256 batchSize
    ) internal override(ERC721, ERC721Enumerable) whenNotPaused {
        super._beforeTokenTransfer(from, to, tokenId, batchSize);
    }
    
    function _burn(uint256 tokenId) internal override(ERC721, ERC721URIStorage) {
        super._burn(tokenId);
    }
    
    function tokenURI(uint256 tokenId) public view override(ERC721, ERC721URIStorage) returns (string memory) {
        return super.tokenURI(tokenId);
    }
    
    function supportsInterface(bytes4 interfaceId) public view override(ERC721, ERC721Enumerable) returns (bool) {
        return super.supportsInterface(interfaceId);
    }
}

