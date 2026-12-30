from organiser.args import parser, require_arg

if __name__ == "__main__":
    args = parser.parse_args()
    # print(
    #     args.hello
    # )

    if getattr(args, "undo"):
        require_arg("history_id", args)