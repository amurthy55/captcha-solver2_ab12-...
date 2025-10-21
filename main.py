{
  "files": [
    {
      "file_name": "index.html",
      "content": "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n    <meta charset=\"UTF-8\">\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n    <title>Captcha Solver</title>\n</head>\n<body>\n    <h1>Captcha Solver</h1>\n    <img id=\"captchaImage\" src=\"\" alt=\"Captcha Image\">\n    <div id=\"captchaText\"></div>\n    <script>\n        function getUrlParameter(name) {\n            name = name.replace(/[\[]/, '\\\\[').replace(/[\]]/, '\\\\]');\n            var regex = new RegExp('[\\\\?&]' + name + '=([^&#]*)');\n            var results = regex.exec(location.search);\n            return results === null ? \"\" : decodeURIComponent(results[1].replace(/\\+/g, ' '));\n        }\n\n        function solveCaptcha(imageSrc) {\n            // Simulate captcha solving logic\n            setTimeout(() => {\n                document.getElementById('captchaText').innerText = 'Solved Captcha Text';\n            }, 15000);\n        }\n\n        window.onload = function() {\n            var url = getUrlParameter('url') || 'data:image/png;base64,iVBORw...';\n            document.getElementById('captchaImage').src = url;\n            solveCaptcha(url);\n        };\n    </script>\n</body>\n</html>"
    },
    {
      "file_name": "README.md",
      "content": "# Captcha Solver\n\n## Summary\nThis application is a simple captcha solver that displays a captcha image from a provided URL and simulates solving the captcha text within 15 seconds.\n\n## Setup\n1. Clone the repository.\n2. Open `index.html` in a web browser.\n\n## Usage\n- To use the app, pass the captcha image URL as a query parameter in the URL. For example:\n  `index.html?url=https://example.com/image.png`\n\n## Code Explanation\n- The app retrieves the captcha image URL from the query parameters.\n- It displays the captcha image and simulates solving it after 15 seconds.\n\n## License\nThis project is licensed under the MIT License.\n\n## Description\nThis app serves as a basic demonstration of how to handle captcha images and simulate solving them using JavaScript."
    },
    {
      "file_name": "LICENSE",
      "content": "MIT License\n\nCopyright (c) 2023 [Your Name]\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\nof this software and associated documentation files (the \"Software\"), to deal\nin the Software without restriction, including without limitation the rights\nto use, copy, modify, merge, publish, distribute, sublicense, and/or sell\ncopies of the Software, and to permit persons to whom the Software is\nfurnished to do so, subject to the following conditions:\n\n..."
    }
  ]
}