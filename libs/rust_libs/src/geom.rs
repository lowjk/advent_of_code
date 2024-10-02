use std::cmp;
use num_traits::{Num, Signed, PrimInt, FromPrimitive};

#[derive(PartialEq, Debug)]
pub struct Point<T>
where
    T: Num + Copy
{
    pub x: T,
    pub y: T,
}

impl<T> Point<T>
where
    T: Num + Copy
{
    pub fn new(x: T, y: T) -> Self {
        Self { x, y }
    }

    pub fn displace(&mut self, x: T, y: T) {
        self.x = self.x + x;
        self.y = self.y + y ;
    }
}

impl<T> Point<T>
where
    T: Num + PrimInt + Signed + Copy
{
    pub fn distance(&self, other: Point<T>, p: u32) -> T {
        (self.x - other.x).abs().pow(p) +
        (self.y - other.y).abs().pow(p)
    }

    pub fn magnitude(&self, p: u32) -> T {
        self.x.abs().pow(p) + self.y.abs().pow(p)
    }
}

#[derive(PartialEq, Debug)]
pub struct Range2D<T>
where
    T: Num + PrimInt + Copy
{
    pub x: (T, T),
    pub y: (T, T),
}

impl<T> Range2D<T> 
where
    T: Num + FromPrimitive + PrimInt + Copy
{
    pub fn from(start: &Point<T>, end: &Point<T>) -> Self {
        Self {
            x: (start.x, end.x),
            y: (start.y, end.y),
        }
    }

    pub fn contains(&self, p: &Point<T>) -> bool {
        let x_min = cmp::min(self.x.0, self.x.1);
        let x_max = cmp::max(self.x.0, self.x.1);
        let y_min = cmp::min(self.y.0, self.y.1);
        let y_max = cmp::max(self.y.0, self.y.1);
        
        let x_range = x_min..(x_max + T::from_u32(1).unwrap());
        let y_range = y_min..(y_max + T::from_u32(1).unwrap());
        x_range.contains(&p.x) && y_range.contains(&p.y)
    }
}

#[cfg(test)]
mod test {
    use super::*;
    
    #[test]
    fn new_point() {
        let p = Point::new(-4, 13);
        assert_eq!(p, Point { x: -4, y: 13 });
    }

    #[test]
    fn displace_point() {
        let mut p = Point::new(0, 0);

        p.displace(3, 4);
        assert_eq!(p, Point::new(3, 4));

        p.displace(9, -17);
        assert_eq!(p, Point::new(12, -13));
    }
    
    #[test]
    fn manhattan_distance() {
        let p1 = Point::new(-3, 3);

        assert_eq!(p1.magnitude(1), 6);

        let p2 = Point::new(4, 16);

        assert_eq!(p1.distance(p2, 1), 20);
    }

    #[test]
    fn square_distance() {
        let p1 = Point::new(2, 1);

        assert_eq!(p1.magnitude(2), 5);

        let p2 = Point::new(5, -3);

        assert_eq!(p1.distance(p2, 2), 25);
    }

    #[test]
    fn create_range() {
        let p1 = Point::new(0, 0);
        let p2 = Point::new(-5, 5);
        let range = Range2D::from(&p1, &p2);

        assert_eq!(range,
            Range2D {
                x: (0, -5),
                y: (0, 5),
            }
        );
    }

    #[test]
    fn range_contains() {
        let range = Range2D::from(&Point::new(-10, -10), &Point::new(10, 10));
        dbg!(&range);

        let p1 = Point::new(3, 3);
        let p2 = Point::new(-10, 10);
        let p3 = Point::new(-16, 9);
        let p4 = Point::new(1, 17);

        assert!(range.contains(&p1));
        assert!(range.contains(&p2));
        assert!(!range.contains(&p3));
        assert!(!range.contains(&p4));
    }
    
    #[test]
    fn line_range_contains() {
        let x_range = Range2D::from(&Point::new(-10, 4), &Point::new(10, 4));

        let p1 = Point::new(4, 4);
        let p2 = Point::new(10, 4);
        let p3 = Point::new(11, 4);
        let p4 = Point::new(4, 6);
        let p5 = Point::new(4, 1);

        assert!( x_range.contains(&p1));
        assert!( x_range.contains(&p2));
        assert!(!x_range.contains(&p3));
        assert!(!x_range.contains(&p4));
        assert!(!x_range.contains(&p5));

        let y_range = Range2D::from(&Point::new(-3, 20), &Point::new(-3, 100000));

        let p6 = Point::new(-3, 25);
        let p7 = Point::new(-3, 100001);
        let p8 = Point::new(-4, 25);

        assert!( y_range.contains(&p6));
        assert!(!y_range.contains(&p7));
        assert!(!y_range.contains(&p8));
    }

    #[test]
    fn point_range_contains() {
        let range = Range2D::from(&Point::new(1, 1), &Point::new(1, 1));

        let p1 = Point::new(1, 1);
        let p2 = Point::new(2, 1);

        assert!( range.contains(&p1));
        assert!(!range.contains(&p2));
    }
}
