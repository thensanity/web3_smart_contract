// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/token/ERC20/extensions/ERC20Burnable.sol";
import "@openzeppelin/contracts/token/ERC20/extensions/ERC20Snapshot.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/security/Pausable.sol";
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";
import "@openzeppelin/contracts/utils/math/SafeMath.sol";

/**
 * @title AdvancedToken
 * @dev Advanced ERC20 token with multiple features including:
 * - Snapshot functionality
 * - Burnable tokens
 * - Pausable transfers
 * - Reentrancy protection
 * - Owner controls
 */
contract AdvancedToken is ERC20, ERC20Burnable, ERC20Snapshot, Ownable, Pausable, ReentrancyGuard {
    using SafeMath for uint256;
    
    // Token configuration
    uint256 public constant MAX_SUPPLY = 1000000 * 10**18; // 1 million tokens
    uint256 public constant INITIAL_SUPPLY = 500000 * 10**18; // 500k tokens
    
    // Fee structure
    uint256 public transferFee = 25; // 0.25% (25 basis points)
    uint256 public burnFee = 10; // 0.1% (10 basis points)
    address public feeRecipient;
    
    // Whitelist functionality
    mapping(address => bool) public whitelisted;
    mapping(address => bool) public blacklisted;
    
    // Events
    event TokensMinted(address indexed to, uint256 amount);
    event TokensBurned(address indexed from, uint256 amount);
    event FeeUpdated(uint256 transferFee, uint256 burnFee);
    event WhitelistUpdated(address indexed account, bool status);
    event BlacklistUpdated(address indexed account, bool status);
    
    constructor(
        string memory name,
        string memory symbol,
        address _feeRecipient
    ) ERC20(name, symbol) {
        require(_feeRecipient != address(0), "Invalid fee recipient");
        feeRecipient = _feeRecipient;
        
        // Mint initial supply to owner
        _mint(msg.sender, INITIAL_SUPPLY);
        
        // Add owner to whitelist
        whitelisted[msg.sender] = true;
    }
    
    /**
     * @dev Mint new tokens (only owner)
     */
    function mint(address to, uint256 amount) external onlyOwner {
        require(totalSupply().add(amount) <= MAX_SUPPLY, "Exceeds max supply");
        _mint(to, amount);
        emit TokensMinted(to, amount);
    }
    
    /**
     * @dev Override transfer to include fees and checks
     */
    function _transfer(address from, address to, uint256 amount) internal override whenNotPaused {
        require(!blacklisted[from] && !blacklisted[to], "Address is blacklisted");
        
        uint256 transferAmount = amount;
        uint256 feeAmount = 0;
        
        // Apply transfer fee if not whitelisted
        if (!whitelisted[from] && !whitelisted[to] && transferFee > 0) {
            feeAmount = amount.mul(transferFee).div(10000);
            transferAmount = amount.sub(feeAmount);
            
            // Transfer fee to recipient
            super._transfer(from, feeRecipient, feeAmount);
        }
        
        // Apply burn fee
        if (burnFee > 0) {
            uint256 burnAmount = amount.mul(burnFee).div(10000);
            transferAmount = transferAmount.sub(burnAmount);
            
            // Burn tokens
            _burn(from, burnAmount);
        }
        
        // Transfer remaining amount
        super._transfer(from, to, transferAmount);
    }
    
    /**
     * @dev Update fee structure (only owner)
     */
    function updateFees(uint256 _transferFee, uint256 _burnFee) external onlyOwner {
        require(_transferFee <= 1000, "Transfer fee too high"); // Max 10%
        require(_burnFee <= 1000, "Burn fee too high"); // Max 10%
        
        transferFee = _transferFee;
        burnFee = _burnFee;
        
        emit FeeUpdated(_transferFee, _burnFee);
    }
    
    /**
     * @dev Update fee recipient (only owner)
     */
    function updateFeeRecipient(address _feeRecipient) external onlyOwner {
        require(_feeRecipient != address(0), "Invalid address");
        feeRecipient = _feeRecipient;
    }
    
    /**
     * @dev Add/remove from whitelist (only owner)
     */
    function updateWhitelist(address account, bool status) external onlyOwner {
        whitelisted[account] = status;
        emit WhitelistUpdated(account, status);
    }
    
    /**
     * @dev Add/remove from blacklist (only owner)
     */
    function updateBlacklist(address account, bool status) external onlyOwner {
        blacklisted[account] = status;
        emit BlacklistUpdated(account, status);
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
     * @dev Create snapshot (only owner)
     */
    function snapshot() external onlyOwner returns (uint256) {
        return _snapshot();
    }
    
    /**
     * @dev Get balance at snapshot
     */
    function getBalanceAtSnapshot(address account, uint256 snapshotId) external view returns (uint256) {
        return balanceOfAt(account, snapshotId);
    }
    
    /**
     * @dev Batch transfer to multiple addresses
     */
    function batchTransfer(address[] calldata recipients, uint256[] calldata amounts) external nonReentrant {
        require(recipients.length == amounts.length, "Arrays length mismatch");
        require(recipients.length <= 100, "Too many recipients");
        
        for (uint256 i = 0; i < recipients.length; i++) {
            _transfer(msg.sender, recipients[i], amounts[i]);
        }
    }
    
    /**
     * @dev Emergency withdraw (only owner)
     */
    function emergencyWithdraw(address token, uint256 amount) external onlyOwner {
        if (token == address(0)) {
            payable(owner()).transfer(amount);
        } else {
            IERC20(token).transfer(owner(), amount);
        }
    }
    
    // Required overrides for multiple inheritance
    function _beforeTokenTransfer(
        address from,
        address to,
        uint256 amount
    ) internal override(ERC20, ERC20Snapshot) {
        super._beforeTokenTransfer(from, to, amount);
    }
}

