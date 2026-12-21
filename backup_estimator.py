def estimate_backup_hours(data_gb: float, speed_mbps: float, efficiency: float = 0.85) -> float:
    """Estimate backup time in hours using practical throughput."""
    if data_gb <= 0 or speed_mbps <= 0:
        raise ValueError("Data size and transfer speed must be positive numbers.")

    # Convert GB (decimal/storage basis) to megabits, then apply practical overhead.
    total_megabits = data_gb * 8000
    effective_mbps = speed_mbps * efficiency
    seconds = total_megabits / effective_mbps
    return seconds / 3600


def main() -> None:
    print("Campus Lab Backup Time Estimator")
    try:
        data_gb = float(input("Enter backup size in GB (e.g., 500): "))
        speed_mbps = float(input("Enter upload/transfer speed in Mbps (e.g., 100): "))
        hours = estimate_backup_hours(data_gb, speed_mbps)
        print(f"Estimated backup time: {hours:.2f} hours")
    except ValueError as exc:
        print(f"Input error: {exc}")


if __name__ == "__main__":
    main()