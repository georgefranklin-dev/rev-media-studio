// REV Media Studio: lower-third templates that every new install starts with
// (lyrics and Bible, orange bar on dark, Montserrat/Archivo). Added once, never overwritten.
export const REV_TEMPLATES: { [id: string]: any } = {
    revLT: {
        name: "REV Lower Third (letra)",
        color: "#FF5A0A",
        category: "song",
        items: [
            {
                style: "left:60px;top:800px;width:1800px;height:220px;padding:20px 40px;background-color:rgb(28 23 20 / 0.88);border-radius:14px;border-left:12px solid #FF5A0A;",
                align: "",
                textFit: "shrinkToFit",
                auto: true,
                lines: [
                    {
                        align: "text-align: center;",
                        text: [
                            {
                                value: "1",
                                style: "font-family:Montserrat;font-size:62px;font-weight:bold;color:#FBF8F1;text-shadow:0px 0px 0px #000000;"
                            }
                        ]
                    }
                ]
            }
        ]
    },
    revLTBiblia: {
        name: "REV Lower Third (Bíblia)",
        color: "#FF5A0A",
        category: "scripture",
        settings: {
            mode: "scripture"
        },
        items: [
            {
                style: "left:60px;top:720px;width:1800px;height:230px;padding:20px 40px;background-color:rgb(28 23 20 / 0.88);border-radius:14px;",
                align: "",
                textFit: "shrinkToFit",
                auto: true,
                lines: [
                    {
                        align: "text-align: left;",
                        text: [
                            {
                                value: "{scripture_number} ",
                                style: "font-family:Montserrat;font-size:34px;color:#FF9A1F;text-shadow:0px 0px 0px #000000;"
                            },
                            {
                                value: "{scripture_text}",
                                style: "font-family:Montserrat;font-weight:500;font-size:56px;color:#FBF8F1;text-shadow:0px 0px 0px #000000;"
                            }
                        ]
                    }
                ]
            },
            {
                style: "left:60px;top:962px;width:660px;height:76px;padding:6px 24px;background-color:#FF5A0A;border-radius:10px;",
                align: "",
                textFit: "shrinkToFit",
                auto: true,
                lines: [
                    {
                        align: "text-align: left;",
                        text: [
                            {
                                value: "{scripture_reference} · {scripture_name}",
                                style: "font-family:Archivo;font-size:34px;font-weight:bold;color:#1C1714;text-shadow:0px 0px 0px #000000;"
                            }
                        ]
                    }
                ]
            }
        ]
    }
}
