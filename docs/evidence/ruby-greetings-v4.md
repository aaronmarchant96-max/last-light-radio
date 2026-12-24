# Ruby's approved greetings

The daytime and nighttime recordings Aaron heard are preserved together for Agy. They have not been installed.

On December 21, 2026 the four archive entries matched the audition folder byte for byte. The extracted backup passed all three manifest checks. To reproduce, run these commands from Games/TTW.

```sh
echo '04f5db5172d41bb838221a250de3e9ffb9d8d4ec551de114f5802a0ac842df4b  LLR-Ruby-Greetings-v4.zip' | (cd ~/Downloads && sha256sum -c -)
cd backups/llr-ruby-greetings-v4/approved
sha256sum -c SHA256SUMS
cmp Day_ruby.wav ~/Downloads/LLR-Ruby-Greetings-v4/Day_ruby.wav
cmp Night_ruby.wav ~/Downloads/LLR-Ruby-Greetings-v4/Night_ruby.wav
```
