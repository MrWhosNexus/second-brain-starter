# Verification: what counts as proof

1. **Run it.** Build, tests, and a look at the real program whenever the claim is about behaviour. No model's opinion overrides a failing check.
2. **The check must fit the claim.** "No code path does X" is not proved by searching for one function name. Ask what would show the claim to be false, and test that.
3. **A test must have failed once.** Break the code or write the test first, and see red. A test that cannot fail proves nothing.
4. **A successful write is not proof.** Read the value back, or look at the result.
5. **Look at visual work.** Open the picture or take the screenshot. Mock data can pass every structural check.
6. **Second pair of eyes for risky work.** A fresh subagent that did not write the code gets the diff and the spec, and is told to find what is wrong. Confirmed problems go back to be fixed, then the check runs again.
7. **Failures that move between runs** usually come from the test setup (two heavy jobs at once), not the code. Rerun alone before debugging.
8. **Report it plainly.** What ran, what came out, what was not checked. Half working is not working.

A plan's code is not verified code. Copying it exactly still needs the proof.
