# Install / remove the watchdog timer (user-level, no root except optional linger)
install:  mkdir -p ~/.config/systemd/user && cp tools/leader/systemd/factoring-watchdog.* ~/.config/systemd/user/ \
          && systemctl --user daemon-reload && systemctl --user enable --now factoring-watchdog.timer
linger:   sudo loginctl enable-linger armando   # optional: keep it running while logged out
remove:   systemctl --user disable --now factoring-watchdog.timer && rm ~/.config/systemd/user/factoring-watchdog.*
status:   systemctl --user list-timers; tail .leader/events.log
