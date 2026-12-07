import csv


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + (2.7182818 ** (-z)))


def expected_class(num: int) -> int:
    """
    Maps (len(str(num)) == 4, '4' in str(num)) -> expected output index (0..3)
    matching your updated forward pass:
      0 (a2_0): 4 digits AND has '4'
      1 (a2_1): not 4 digits AND no '4'
      2 (a2_2): 4 digits AND no '4'
      3 (a2_3): not 4 digits AND has '4'
    """
    s = str(num)
    is_len_4 = len(s) == 4
    has_4 = "4" in s

    if is_len_4 and has_4:
        return 0
    if (not is_len_4) and (not has_4):
        return 1
    if is_len_4 and (not has_4):
        return 2
    return 3


def forward(num: int) -> list[float]:
    s = str(num)
    a0_0 = len(s) / 10.0
    a0_1 = 0.1 if "4" in set(s) else 0.0

    hw0_0, hw0_1, hb0 = 0.0, 3.0, -0.9
    a1_0 = sigmoid(hw0_0 * a0_0 + hw0_1 * a0_1 + hb0)

    hw1_0, hw1_1, hb1 = 4.0, 0.0, -0.7
    a1_1 = sigmoid(hw1_0 * a0_0 + hw1_1 * a0_1 + hb1)

    ow0_0, ow0_1, ob0 = 1.0, 1.0, -0.46
    a2_0 = sigmoid(ow0_0 * a1_0 + ow0_1 * a1_1 + ob0)

    ow1_0, ow1_1, ob1 = -1.0, -1.0, 1.5
    a2_1 = sigmoid(ow1_0 * a1_0 + ow1_1 * a1_1 + ob1)

    ow2_0, ow2_1, ob2 = 1.0, -1.0, 0.17
    a2_2 = sigmoid(ow2_0 * a1_1 + ow2_1 * a1_0 + ob2)

    ow3_0, ow3_1, ob3 = -1.0, 2.0, 0.52
    a2_3 = sigmoid(ow3_0 * a1_1 + ow3_1 * a1_0 + ob3)

    return [a2_0, a2_1, a2_2, a2_3]


def run_sweep(start: int = 1, end: int = 9999) -> None:
    total = 0
    correct = 0
    mismatches: list[str] = []
    margins: list[tuple[float, int, int, int, list[float]]] = []

    with open("sweep_results.csv", "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow([
            "number", "length", "has_4", "expected_idx", "predicted_idx",
            "expected_neuron", "predicted_neuron", "match", "margin",
            "a2_0", "a2_1", "a2_2", "a2_3"
        ])

        for num in range(start, end + 1):
            outs = forward(num)
            ranked = sorted(
                ((val, idx) for idx, val in enumerate(outs)),
                reverse=True
            )
            top1_val, pred_idx = ranked[0]
            top2_val, _ = ranked[1]
            margin = top1_val - top2_val

            exp_idx = expected_class(num)
            is_match = int(pred_idx == exp_idx)

            total += 1
            correct += is_match
            margins.append((margin, num, exp_idx, pred_idx, outs))

            s = str(num)
            writer.writerow([
                num,
                len(s),
                int("4" in s),
                exp_idx,
                pred_idx,
                f"a2_{exp_idx}",
                f"a2_{pred_idx}",
                is_match,
                round(margin, 6),
                *(round(x, 6) for x in outs),
            ])

            if not is_match:
                mismatches.append(
                    f"num={num:4d} | exp=a2_{exp_idx} pred=a2_{pred_idx} | "
                    f"margin={margin:+.5f} | outs={[round(x, 4) for x in outs]}"
                )

    margins.sort(key=lambda item: item[0])
    accuracy = (correct / total) * 100.0

    with open("sweep_report.txt", "w", encoding="utf-8") as report_file:
        report_file.write(f"Range: {start}..{end}\n")
        report_file.write(f"Accuracy: {correct}/{total} ({accuracy:.2f}%)\n")
        report_file.write(f"Total mismatches: {len(mismatches)}\n\n")

        report_file.write("=== Smallest 20 Margins ===\n")
        for margin, num, exp_idx, pred_idx, outs in margins[:20]:
            report_file.write(
                f"margin={margin:+.6f} | num={num:4d} | "
                f"exp=a2_{exp_idx} pred=a2_{pred_idx} | "
                f"outs={[round(x, 4) for x in outs]}\n"
            )

        report_file.write("\n=== Mismatches ===\n")
        report_file.write("\n".join(mismatches) if mismatches else "None")

    print(f"Accuracy: {correct}/{total} ({accuracy:.2f}%) | Mismatches: {len(mismatches)}")
    tight_m, tight_num, tight_exp, tight_pred, _ = margins[0]
    print(f"Tightest margin: {tight_m:+.6f} on num={tight_num} (exp=a2_{tight_exp}, pred=a2_{tight_pred})")
    print("Saved sweep_results.csv and sweep_report.txt")


if __name__ == "__main__":
    run_sweep(1, 9999)
