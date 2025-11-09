// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

import "@openzeppelin/contracts/security/ReentrancyGuard.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/security/Pausable.sol";
import "@openzeppelin/contracts/token/ERC721/IERC721.sol";
import "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import "@openzeppelin/contracts/utils/math/SafeMath.sol";

/**
 * @title NFTMarketplace
 * @dev Advanced NFT marketplace with multiple features including:
 * - Buy/Sell NFTs
 * - Auction system
 * - Offer system
 * - Escrow functionality
 * - Multi-token support
 */
contract NFTMarketplace is ReentrancyGuard, Ownable, Pausable {
    using SafeMath for uint256;
    
    // Structs
    struct Listing {
        address seller;
        address nftContract;
        uint256 tokenId;
        uint256 price;
        address paymentToken;
        bool active;
        uint256 timestamp;
    }
    
    struct Auction {
        address seller;
        address nftContract;
        uint256 tokenId;
        uint256 startingPrice;
        uint256 highestBid;
        address highestBidder;
        uint256 endTime;
        bool active;
        address paymentToken;
    }
    
    struct Offer {
        address offerer;
        address nftContract;
        uint256 tokenId;
        uint256 amount;
        address paymentToken;
        uint256 expirationTime;
        bool active;
    }
    
    // State variables
    uint256 public listingIdCounter;
    uint256 public auctionIdCounter;
    uint256 public offerIdCounter;
    
    // Mappings
    mapping(uint256 => Listing) public listings;
    mapping(uint256 => Auction) public auctions;
    mapping(uint256 => Offer) public offers;
    mapping(address => bool) public supportedPaymentTokens;
    mapping(address => bool) public supportedNFTContracts;
    
    // Fee structure
    uint256 public platformFee = 250; // 2.5% (250 basis points)
    address public feeRecipient;
    
    // Events
    event NFTListed(uint256 indexed listingId, address indexed seller, address nftContract, uint256 tokenId, uint256 price);
    event NFTSold(uint256 indexed listingId, address indexed buyer, uint256 price);
    event ListingCancelled(uint256 indexed listingId);
    
    event AuctionCreated(uint256 indexed auctionId, address indexed seller, address nftContract, uint256 tokenId, uint256 startingPrice);
    event BidPlaced(uint256 indexed auctionId, address indexed bidder, uint256 amount);
    event AuctionEnded(uint256 indexed auctionId, address indexed winner, uint256 winningBid);
    event AuctionCancelled(uint256 indexed auctionId);
    
    event OfferMade(uint256 indexed offerId, address indexed offerer, address nftContract, uint256 tokenId, uint256 amount);
    event OfferAccepted(uint256 indexed offerId);
    event OfferCancelled(uint256 indexed offerId);
    
    event PaymentTokenUpdated(address indexed token, bool supported);
    event NFTContractUpdated(address indexed contractAddr, bool supported);
    event PlatformFeeUpdated(uint256 newFee);
    
    constructor(address _feeRecipient) {
        require(_feeRecipient != address(0), "Invalid fee recipient");
        feeRecipient = _feeRecipient;
        
        // Support ETH as default payment token
        supportedPaymentTokens[address(0)] = true;
    }
    
    /**
     * @dev List NFT for sale
     */
    function listNFT(
        address nftContract,
        uint256 tokenId,
        uint256 price,
        address paymentToken
    ) external nonReentrant whenNotPaused {
        require(supportedNFTContracts[nftContract], "NFT contract not supported");
        require(supportedPaymentTokens[paymentToken], "Payment token not supported");
        require(price > 0, "Price must be greater than 0");
        require(IERC721(nftContract).ownerOf(tokenId) == msg.sender, "Not token owner");
        require(IERC721(nftContract).getApproved(tokenId) == address(this) || 
                IERC721(nftContract).isApprovedForAll(msg.sender, address(this)), "Contract not approved");
        
        listingIdCounter++;
        uint256 listingId = listingIdCounter;
        
        listings[listingId] = Listing({
            seller: msg.sender,
            nftContract: nftContract,
            tokenId: tokenId,
            price: price,
            paymentToken: paymentToken,
            active: true,
            timestamp: block.timestamp
        });
        
        emit NFTListed(listingId, msg.sender, nftContract, tokenId, price);
    }
    
    /**
     * @dev Buy listed NFT
     */
    function buyNFT(uint256 listingId) external payable nonReentrant whenNotPaused {
        Listing storage listing = listings[listingId];
        require(listing.active, "Listing not active");
        require(listing.seller != msg.sender, "Cannot buy own NFT");
        
        uint256 totalPrice = listing.price;
        uint256 platformFeeAmount = totalPrice.mul(platformFee).div(10000);
        uint256 sellerAmount = totalPrice.sub(platformFeeAmount);
        
        // Handle payment
        if (listing.paymentToken == address(0)) {
            require(msg.value >= totalPrice, "Insufficient payment");
            
            // Refund excess
            if (msg.value > totalPrice) {
                payable(msg.sender).transfer(msg.value.sub(totalPrice));
            }
            
            // Transfer to seller and platform
            payable(listing.seller).transfer(sellerAmount);
            payable(feeRecipient).transfer(platformFeeAmount);
        } else {
            require(msg.value == 0, "ETH not needed for token payment");
            IERC20(listing.paymentToken).transferFrom(msg.sender, listing.seller, sellerAmount);
            IERC20(listing.paymentToken).transferFrom(msg.sender, feeRecipient, platformFeeAmount);
        }
        
        // Transfer NFT
        IERC721(listing.nftContract).safeTransferFrom(listing.seller, msg.sender, listing.tokenId);
        
        // Update listing
        listing.active = false;
        
        emit NFTSold(listingId, msg.sender, totalPrice);
    }
    
    /**
     * @dev Cancel listing
     */
    function cancelListing(uint256 listingId) external nonReentrant {
        Listing storage listing = listings[listingId];
        require(listing.active, "Listing not active");
        require(listing.seller == msg.sender, "Not listing owner");
        
        listing.active = false;
        
        emit ListingCancelled(listingId);
    }
    
    /**
     * @dev Create auction
     */
    function createAuction(
        address nftContract,
        uint256 tokenId,
        uint256 startingPrice,
        uint256 duration,
        address paymentToken
    ) external nonReentrant whenNotPaused {
        require(supportedNFTContracts[nftContract], "NFT contract not supported");
        require(supportedPaymentTokens[paymentToken], "Payment token not supported");
        require(startingPrice > 0, "Starting price must be greater than 0");
        require(duration > 0, "Duration must be greater than 0");
        require(IERC721(nftContract).ownerOf(tokenId) == msg.sender, "Not token owner");
        require(IERC721(nftContract).getApproved(tokenId) == address(this) || 
                IERC721(nftContract).isApprovedForAll(msg.sender, address(this)), "Contract not approved");
        
        auctionIdCounter++;
        uint256 auctionId = auctionIdCounter;
        
        auctions[auctionId] = Auction({
            seller: msg.sender,
            nftContract: nftContract,
            tokenId: tokenId,
            startingPrice: startingPrice,
            highestBid: 0,
            highestBidder: address(0),
            endTime: block.timestamp.add(duration),
            active: true,
            paymentToken: paymentToken
        });
        
        emit AuctionCreated(auctionId, msg.sender, nftContract, tokenId, startingPrice);
    }
    
    /**
     * @dev Place bid on auction
     */
    function placeBid(uint256 auctionId) external payable nonReentrant whenNotPaused {
        Auction storage auction = auctions[auctionId];
        require(auction.active, "Auction not active");
        require(block.timestamp < auction.endTime, "Auction ended");
        require(auction.seller != msg.sender, "Cannot bid on own auction");
        
        uint256 bidAmount = auction.paymentToken == address(0) ? msg.value : 0;
        
        if (auction.paymentToken != address(0)) {
            // For ERC20 tokens, amount should be passed as parameter
            // This is a simplified version - in practice, you'd need to handle ERC20 transfers
            revert("ERC20 bidding not implemented in this example");
        }
        
        require(bidAmount >= auction.startingPrice, "Bid below starting price");
        require(bidAmount > auction.highestBid, "Bid too low");
        
        // Refund previous highest bidder
        if (auction.highestBidder != address(0)) {
            payable(auction.highestBidder).transfer(auction.highestBid);
        }
        
        // Update auction
        auction.highestBid = bidAmount;
        auction.highestBidder = msg.sender;
        
        emit BidPlaced(auctionId, msg.sender, bidAmount);
    }
    
    /**
     * @dev End auction
     */
    function endAuction(uint256 auctionId) external nonReentrant {
        Auction storage auction = auctions[auctionId];
        require(auction.active, "Auction not active");
        require(block.timestamp >= auction.endTime, "Auction not ended");
        
        auction.active = false;
        
        if (auction.highestBidder != address(0)) {
            // Transfer NFT to winner
            IERC721(auction.nftContract).safeTransferFrom(auction.seller, auction.highestBidder, auction.tokenId);
            
            // Handle payment
            uint256 platformFeeAmount = auction.highestBid.mul(platformFee).div(10000);
            uint256 sellerAmount = auction.highestBid.sub(platformFeeAmount);
            
            payable(auction.seller).transfer(sellerAmount);
            payable(feeRecipient).transfer(platformFeeAmount);
            
            emit AuctionEnded(auctionId, auction.highestBidder, auction.highestBid);
        }
    }
    
    /**
     * @dev Make offer on NFT
     */
    function makeOffer(
        address nftContract,
        uint256 tokenId,
        uint256 amount,
        address paymentToken,
        uint256 expirationTime
    ) external payable nonReentrant whenNotPaused {
        require(supportedNFTContracts[nftContract], "NFT contract not supported");
        require(supportedPaymentTokens[paymentToken], "Payment token not supported");
        require(amount > 0, "Amount must be greater than 0");
        require(expirationTime > block.timestamp, "Invalid expiration time");
        
        offerIdCounter++;
        uint256 offerId = offerIdCounter;
        
        offers[offerId] = Offer({
            offerer: msg.sender,
            nftContract: nftContract,
            tokenId: tokenId,
            amount: amount,
            paymentToken: paymentToken,
            expirationTime: expirationTime,
            active: true
        });
        
        emit OfferMade(offerId, msg.sender, nftContract, tokenId, amount);
    }
    
    /**
     * @dev Accept offer
     */
    function acceptOffer(uint256 offerId) external nonReentrant whenNotPaused {
        Offer storage offer = offers[offerId];
        require(offer.active, "Offer not active");
        require(block.timestamp < offer.expirationTime, "Offer expired");
        require(IERC721(offer.nftContract).ownerOf(offer.tokenId) == msg.sender, "Not token owner");
        
        offer.active = false;
        
        // Transfer NFT
        IERC721(offer.nftContract).safeTransferFrom(msg.sender, offer.offerer, offer.tokenId);
        
        // Handle payment
        uint256 platformFeeAmount = offer.amount.mul(platformFee).div(10000);
        uint256 sellerAmount = offer.amount.sub(platformFeeAmount);
        
        if (offer.paymentToken == address(0)) {
            payable(msg.sender).transfer(sellerAmount);
            payable(feeRecipient).transfer(platformFeeAmount);
        } else {
            IERC20(offer.paymentToken).transferFrom(offer.offerer, msg.sender, sellerAmount);
            IERC20(offer.paymentToken).transferFrom(offer.offerer, feeRecipient, platformFeeAmount);
        }
        
        emit OfferAccepted(offerId);
    }
    
    // Admin functions
    function updatePaymentToken(address token, bool supported) external onlyOwner {
        supportedPaymentTokens[token] = supported;
        emit PaymentTokenUpdated(token, supported);
    }
    
    function updateNFTContract(address contractAddr, bool supported) external onlyOwner {
        supportedNFTContracts[contractAddr] = supported;
        emit NFTContractUpdated(contractAddr, supported);
    }
    
    function updatePlatformFee(uint256 _platformFee) external onlyOwner {
        require(_platformFee <= 1000, "Fee too high"); // Max 10%
        platformFee = _platformFee;
        emit PlatformFeeUpdated(_platformFee);
    }
    
    function pause() external onlyOwner {
        _pause();
    }
    
    function unpause() external onlyOwner {
        _unpause();
    }
    
    function emergencyWithdraw(address token, uint256 amount) external onlyOwner {
        if (token == address(0)) {
            payable(owner()).transfer(amount);
        } else {
            IERC20(token).transfer(owner(), amount);
        }
    }
}

