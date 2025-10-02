# 2025 GTG Tech Conference Quantum Computing Workshop

The following repository is a public version of the one used for the 2025 GTG
Tech Conference _Quantum Computing_ workshop.

## Required Setup for Workshop Attendees

If you are attending my talk you'll want to follow these setup instructions
_prior_ to the talk. We'll be moving really fast to cover everything in an hour,
so don't wait until the beginning of the talk to do these steps!

So let's get one big thing out of the way: these instructions are only targeted
at those running MacOS. If you're running Windows I'm afraid you'll mostly have
to figure out the equivalent steps yourself.

### 1. Software

You'll need the following installed on your machine:

1. `aws` CLI
2. [uv](https://docs.astral.sh/uv/getting-started/installation/)

For Windows users, you also need to install Visual C++ 14.0 or greater. You can
get it with the [Microsoft C++ Build
Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/). Windows
users will need administrator access to their local machine to install and run
this workshop (based on my testing).

### 2. AWS Access

Redacted for public repository.

### 3. Cloning & Installing Dependencies

After setting up your AWS configuration, run the following command from the root
of this repository:

```bash
uv sync --all-groups --locked
```

### 4. Running

Verify that you can run the workshop by running:

```bash
uv run poe login
```

followed by:

```bash
uv run poe workshop
```

The above should open the workshop notebook in your default browser. You can
`Ctrl+C` your terminal to stop the service. If you haven't worked with Jupyter
notebooks before, you should probably play around a little bit to get familiar
with the interface, creating cells, etc.
[Here](https://www.edureka.co/blog/wp-content/uploads/2018/10/Jupyter_Notebook_CheatSheet_Edureka.pdf)
is a handy cheat sheet I found as well.

Make sure that you can run the cell filled out for you by pressing
`Shift+Enter`. You should see a message that says "Connected to Amazon Braket!".
