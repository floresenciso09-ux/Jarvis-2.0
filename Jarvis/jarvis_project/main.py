from config.config import load_config


def main():
    cfg = load_config()
    print("Jarvis scaffold listo. Variables cargadas:", {k: bool(v) for k,v in cfg.items()})


if __name__ == "__main__":
    main()
