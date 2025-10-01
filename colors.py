class Colors:
    dark_grey = (26, 31, 40)
    green = (46, 231, 23)
    red = (232, 18, 18)
    orange = (226, 116, 17)
    yellow = (237, 234, 4)
    purple = (166, 0, 245)
    cyan = (21, 204, 209)
    blue = (13, 63, 216)

    @classmethod
    def get_cell_colors(cls):
        return [
            cls.dark_grey,
            cls.green,
            cls.red,
            cls.orange,
            cls.yellow,
            cls.purple,
            cls.cyan,
            cls.blue,
        ]

if __name__ == "__main__":
    print(Colors.get_cell_colors())