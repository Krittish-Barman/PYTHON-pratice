def getRequests(user, time, k, t):
    """
    Count how many requests by each user are valid:
    - A request is valid if, within a time window of 't',
      a user has made at most 'k' requests.
    """
    from collections import defaultdict, deque

    # Store valid requests count for each user
    valid_counts = defaultdict(int)

    # Dictionary of queues: user -> recent request timestamps
    requests_window = defaultdict(deque)

    for u, ts in zip(user, time):
        q = requests_window[u]

        # Remove old requests outside the time window
        while q and ts - q[0] >= t:
            q.popleft()

        # Check if user has already made k requests in this window
        if len(q) < k:
            valid_counts[u] += 1  # Count this as valid
            q.append(ts)

    # Return results in the same order as unique users appeared
    results = []
    seen = set()
    for u in user:
        if u not in seen:
            results.append(valid_counts[u])
            seen.add(u)
    return results


# -----------------------------
# Example Run (your input case)
# -----------------------------
if __name__ == "__main__":
    user = [1, 1]
    time = [1, 2]
    k = 1
    t = 2

    result = getRequests(user, time, k, t)
    print(result)   # Expected output: [1]
