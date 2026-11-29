
class ThemeManager:

    THEMES = {
        "MILITARY": {
            "background": "#030b06",
            "panel": "#07180d",
            "primary": "#39ff14",
            "secondary": "#00ff88",
            "text": "#caffc1",
            "border": "#168b35"
        },

        "THERMAL": {
            "background": "#160600",
            "panel": "#291006",
            "primary": "#ff6a00",
            "secondary": "#ff2020",
            "text": "#ffe0bd",
            "border": "#b84200"
        },

        "ROBOTIC": {
            "background": "#020817",
            "panel": "#07152b",
            "primary": "#00d9ff",
            "secondary": "#3478ff",
            "text": "#c9f5ff",
            "border": "#1768b5"
        }
    }

    @classmethod
    def get_theme(cls, name):
        return cls.THEMES.get(
            name.upper(),
            cls.THEMES["MILITARY"]
        )

    @classmethod
    def get_stylesheet(cls, name):
        theme = cls.get_theme(name)

        return f"""
        QMainWindow, QWidget {{
            background-color: {theme["background"]};
            color: {theme["text"]};
        }}

        QFrame {{
            background-color: {theme["panel"]};
            border: 1px solid {theme["border"]};
            border-radius: 8px;
        }}

        QLabel {{
            color: {theme["primary"]};
        }}

        QPushButton {{
            background-color: {theme["panel"]};
            color: {theme["primary"]};
            border: 1px solid {theme["primary"]};
            padding: 8px;
            border-radius: 5px;
            font-weight: bold;
        }}

        QPushButton:hover {{
            background-color: {theme["primary"]};
            color: #000000;
        }}
        """
      
