#!/bin/bash
cd /Users/k.puthussery/Documents/MORVA
P=(uv run morva --data-config configs/v4/data.yaml --exp-config configs/v4/experiment.yaml)
cmds=(
"baselines --split test --confirm-test"
"baselines --split transfer_test --region oslofjord --confirm-test"
"baselines --split transfer_test --region skagen --confirm-test"
"gbm --split test --confirm-test"
"gbm --split transfer_test --region oslofjord --confirm-test"
"gbm --split transfer_test --region skagen --confirm-test"
"intervals --split test --feature-set E_fairway --sweep --confirm-test"
"intervals --split test --feature-set A_motion --sweep --confirm-test"
"intervals --split test --feature-set H_wind_current --sweep --confirm-test"
"deviation --split test --confirm-test"
"deviation --split transfer_test --region oslofjord --confirm-test"
"deviation --split transfer_test --region skagen --confirm-test"
)
i=0
for c in "${cmds[@]}"; do
  i=$((i+1))
  before=$(ls results/v4/runs | sort)
  echo "=== [$i] $c START $(date -u +%FT%TZ)"
  "${P[@]}" $c > results/v4/test_pass_logs/test_$(printf %02d $i).log 2>&1
  rc=$?
  new=$(comm -13 <(echo "$before") <(ls results/v4/runs | sort) | tr '\n' ' ')
  echo "=== [$i] END $(date -u +%FT%TZ) exit=$rc run=$new"
  if [ $rc -ne 0 ]; then tail -20 results/v4/test_pass_logs/test_$(printf %02d $i).log; exit $rc; fi
done
echo "=== [13] v4_decide START $(date -u +%FT%TZ)"
uv run python scripts/v4_decide.py results/v4 --split test --write results/v4/tables/v4_decision_test.md > results/v4/test_pass_logs/test_13.log 2>&1
rc=$?
echo "=== [13] END $(date -u +%FT%TZ) exit=$rc"
cat results/v4/test_pass_logs/test_13.log
exit $rc
