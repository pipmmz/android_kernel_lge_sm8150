from pathlib import Path

p = Path('.github/workflows/build-v50-droidspaces.yml')
s = p.read_text()
marker = 'xt_qtaguid.c is absent in this LG tree; patch 01 is not applicable.'

if marker not in s:
    old = '''          for patch_file in "${patches[@]}"; do
            echo
            echo "Patch: $(basename "$patch_file")"

            if patch -p1 --dry-run --silent < "$patch_file"; then
'''
    new = '''          for patch_file in "${patches[@]}"; do
            echo
            patch_name="$(basename "$patch_file")"
            echo "Patch: $patch_name"

            # The LG V50 4.14.190 tree carries the stale QTAGUID config symbol
            # but no net/netfilter/xt_qtaguid.c implementation. Patch 01 fixes
            # that implementation, so it is not applicable when the file is absent.
            if [ "$patch_name" = "01.fix_kernel_panic_in_xt_qtaguid.patch" ] && \\
               [ ! -e net/netfilter/xt_qtaguid.c ]; then
              echo "::notice::xt_qtaguid.c is absent in this LG tree; patch 01 is not applicable."
              continue
            fi

            if patch -p1 --dry-run --silent < "$patch_file"; then
'''
    if old not in s:
        raise SystemExit('Expected Droidspaces patch loop was not found')
    p.write_text(s.replace(old, new, 1))
