#!/usr/bin/env bash
# SoundCloud API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the SoundCloud API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search lofi
#   bash examples/curl.sh track "<track url>"   # search 结果里的 url / the url from a search result
#   bash examples/curl.sh artist "<artist url>" # search 结果里的 artist_url / the artist_url from a search result
#   bash examples/curl.sh search_playlists lofi
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|track|artist|search_playlists> <value>"}
value=${2:?"value: a keyword, a track url or an artist url"}

case "$action" in
  search | search_playlists) params="{\"keyword\":\"$value\"}" ;;
  track | artist)            params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, track, artist or search_playlists)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"soundcloud\",\"action\":\"$action\",\"params\":$params}"
echo
