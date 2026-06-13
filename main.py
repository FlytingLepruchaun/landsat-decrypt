from PIL import Image

class NameError(Exception):
    pass

def merge(im1: Image.Image, im2: Image.Image) -> Image.Image:
    w = im1.size[0] + im2.size[0]
    h = max(im1.size[1], im2.size[1])
    im = Image.new("RGBA", (w, h))

    im.paste(im1)
    im.paste(im2, (im1.size[0], 0))

    return im


width = 1175
height = 2817

def processor(string: str) -> Image.Image:
    out_w = width * len(string) + 100 * (len(string) - 1)
    out_h = height

    out = Image.new("RGBA", (out_w, out_h), (0, 0, 0, 0))
    blank = Image.new("RGBA", (100, out_h), (255, 255, 255, 255))
    
    i = 0
    for ch in string:
        src = Image.open("src_img/"+"I"+"/i-4-HoluhraunIceField-iceland.png")
        out.paste(src, ((width + 100) * i, 0))

        if i != len(string) - 1:
            out.paste(blank, (width * (i + 1) + 100 * i ,0))

        i += 1

    return out


def main():
    name = input("Enter your name: ").upper()

    if not name.isalpha():
        raise NameError("Name can contain only alphabets.")
    
    im = processor(name)
    im.save("test.png", "png")

if __name__ == "__main__":
    main()