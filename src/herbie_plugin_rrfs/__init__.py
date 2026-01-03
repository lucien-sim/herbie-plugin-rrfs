class refs:
    def template(self):
        self.DESCRIPTION = "Rapid Refresh Forecast System (RRFS) Ensemble"
        self.DETAILS = {
            "aws product description": "https://registry.opendata.aws/noaa-rrfs/",
        }

        self.PRODUCTS = {
            # Below are ensemble products found in ensprod/
            "prslev": "",
            "testbed": "",
            "nbmfld": "",
        }

        # Format the member argument
        # member can be one of {'control', 'mem000#'}
        if isinstance(self.member, int):
            self.member = f"m{self.member:03d}"

        # Format the product parameter
        if self.product == "prs":
            self.product = "prslev"
        elif self.product == "nbm": 
            self.product = "nbmfld"

        # Format the domain parameter
        if self.domain == "conus":
            self.domain = (
                "conus"  # We'll handle the "_3km" part in the URL generation
            )
        elif self.domain == "alaska":
            self.domain = "ak"
            res = "3km"
        elif self.domain == "hawaii":
            self.domain = "hi"
            res = "2p5km"
        elif self.domain == "puerto rico":
            self.domain = "pr"
            res = "2p5km"
        elif self.domain == "north america":
            self.domain = "na"
            res = "3km"
        elif self.domain is None:
            self.domain = "conus"
            res = "3km"

        if self.product == "testbed" and self.domain not in ("conus", "na"):
            raise ValueError("testbed product only available for domain=na, conus")
        elif self.product == "nbmfld" and self.domain not in ('na',): 
            raise ValueError("nbmfld product only available for domain=na")

        def generate_url() -> str:
            url = (
                f"https://noaa-rrfs-pds.s3.amazonaws.com/rrfs_a/refs.{self.date:%Y%m%d/%H}/{self.member}/"
                f"rrfs.t{self.date:%H}z.{self.member}.{self.product}.f{self.fxx:03d}.{res}.{self.domain}.grib2"
            )
            return url.replace("..", ".")

        urls = [
            generate_url()
        ]

        # Create separate sources for each URL
        self.SOURCES = {f"aws_{i}": url for i, url in enumerate(urls)}

        self.LOCALFILE = f"{self.member}/{self.get_remoteFileName}"
