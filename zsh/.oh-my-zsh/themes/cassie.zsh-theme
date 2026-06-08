if [ "$USERNAME" = "root" ]
then CARETCOLOR="201"
else CARETCOLOR="51"
fi

local return_code="%(?..%{%F{201}%}%? ↵%{%f%})"

PROMPT='%{%F{201}%}  %{$reset_color%}%{%F{226}%}%3~ $(git_prompt_info)%{%F{$CARETCOLOR}%}%#%{${reset_color}%} '

RPS1='$(vi_mode_prompt_info) ${return_code}'

ZSH_THEME_GIT_PROMPT_PREFIX="%{%F{51}%}‹"
ZSH_THEME_GIT_PROMPT_SUFFIX="› %{$reset_color%}"

MODE_INDICATOR="%{%F{201}%}<<<%{%f%}"
