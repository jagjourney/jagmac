#!/bin/bash
# Safe GitHub Push Script for JagMac
# This script will help you push to GitHub safely

echo "=========================================="
echo "  JagMac - Push to GitHub"
echo "=========================================="
echo ""
echo "⚠️  IMPORTANT: If you shared your GitHub token, REVOKE IT NOW!"
echo "   Go to: https://github.com/settings/tokens"
echo ""
echo "Choose authentication method:"
echo ""
echo "1) Use GitHub CLI (gh) - RECOMMENDED"
echo "2) Use Personal Access Token (create a new one)"
echo "3) Use SSH key"
echo ""
read -p "Enter choice (1-3): " choice

case $choice in
    1)
        echo ""
        echo "Installing/using GitHub CLI..."
        if ! command -v gh &> /dev/null; then
            echo "Installing GitHub CLI with Homebrew..."
            brew install gh
        fi

        echo ""
        echo "Authenticating with GitHub..."
        gh auth login

        echo ""
        echo "Pushing to GitHub..."
        git push -u origin main

        echo ""
        echo "✓ Done! Check your repo at: https://github.com/jagjourney/jagmac"
        ;;

    2)
        echo ""
        echo "Create a NEW Personal Access Token:"
        echo "1. Go to: https://github.com/settings/tokens"
        echo "2. Click 'Generate new token (classic)'"
        echo "3. Give it a name: 'JagMac Deploy'"
        echo "4. Select scopes: 'repo' (all repo permissions)"
        echo "5. Click 'Generate token'"
        echo "6. COPY the token (you'll only see it once)"
        echo ""
        read -p "Paste your NEW token here: " token

        if [ -z "$token" ]; then
            echo "Error: No token provided"
            exit 1
        fi

        echo ""
        echo "Pushing to GitHub..."
        git push https://${token}@github.com/jagjourney/jagmac.git main

        echo ""
        echo "✓ Done! Check your repo at: https://github.com/jagjourney/jagmac"
        echo ""
        echo "⚠️  IMPORTANT: Keep your token secure!"
        echo "   Store it safely (like in Keychain)"
        ;;

    3)
        echo ""
        echo "Using SSH key..."
        echo ""

        if [ ! -f ~/.ssh/id_ed25519.pub ] && [ ! -f ~/.ssh/id_rsa.pub ]; then
            echo "No SSH key found. Generating one..."
            read -p "Enter your GitHub email: " email
            ssh-keygen -t ed25519 -C "$email"
            eval "$(ssh-agent -s)"
            ssh-add ~/.ssh/id_ed25519
        fi

        echo ""
        echo "Your public key:"
        cat ~/.ssh/id_ed25519.pub 2>/dev/null || cat ~/.ssh/id_rsa.pub
        echo ""
        echo "Copy the key above and add it to GitHub:"
        echo "1. Go to: https://github.com/settings/keys"
        echo "2. Click 'New SSH key'"
        echo "3. Paste your public key"
        echo "4. Click 'Add SSH key'"
        echo ""
        read -p "Press ENTER when you've added the key to GitHub..."

        # Change remote to SSH
        git remote set-url origin git@github.com:jagjourney/jagmac.git

        echo ""
        echo "Pushing to GitHub..."
        git push -u origin main

        echo ""
        echo "✓ Done! Check your repo at: https://github.com/jagjourney/jagmac"
        ;;

    *)
        echo "Invalid choice"
        exit 1
        ;;
esac

echo ""
echo "=========================================="
echo "  Successfully pushed to GitHub!"
echo "=========================================="
