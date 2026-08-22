from raavone_executor import (
    ExecutionPlan,
    ExecutionStep,
    Executor,
)


def greet(context, metadata):
    name = metadata.get("name", "World")
    return f"Hello, {name}!"


def main():
    executor = Executor()

    executor.dispatcher.register("greet", greet)

    plan = ExecutionPlan(
        id="basic-plan",
        steps=[
            ExecutionStep(
                id="step_1",
                name="Greeting",
                action="greet",
                metadata={"name": "RaavOne"},
            )
        ],
    )

    result = executor.execute(plan)

    print(f"Status: {result.status.value}")

    for step_result in result.step_results:
        print(f"Step: {step_result.step_id}")
        print(f"Success: {step_result.success}")
        print(f"Output: {step_result.output}")


if __name__ == "__main__":
    main()