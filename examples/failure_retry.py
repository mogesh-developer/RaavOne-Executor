from raavone_executor import (
    ExecutionPlan,
    ExecutionStep,
    Executor,
)
from raavone_executor.execution import RetryPolicy


attempts = 0


def flaky_action(context, metadata):
    global attempts

    attempts += 1

    print(f"Attempt {attempts}")

    if attempts < 3:
        raise RuntimeError("Temporary failure")

    return "Action succeeded"


def main():
    executor = Executor(
        retry_policy=RetryPolicy(
            max_attempts=3,
        )
    )

    executor.dispatcher.register(
        "flaky",
        flaky_action,
    )

    plan = ExecutionPlan(
        id="retry-plan",
        steps=[
            ExecutionStep(
                id="step_1",
                name="Flaky operation",
                action="flaky",
            )
        ],
    )

    result = executor.execute(plan)

    print(f"Status: {result.status.value}")
    print(f"Output: {result.step_results[0].output}")


if __name__ == "__main__":
    main()