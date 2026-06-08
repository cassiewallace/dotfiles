# Themes
ZSH_THEME="cassie"

# ZSH Configuration
export ZSH="$HOME/.oh-my-zsh"
DISABLE_UPDATE_PROMPT="true"
plugins=(git)
source $ZSH/oh-my-zsh.sh

# Aliases
source $HOME/.aliases

# Environment
export PATH="$HOME/.local/bin:$PATH"
export FAY_USER="cassie"
